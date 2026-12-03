#!/usr/bin/env python3
"""Zero-dependency parallel CLI verifier for registry/contracts.json against any phoenix-1 LCD.
Re-verifies code_id, wasm_sha256, wasm_admin, admin pubkey/contract type, and operational owner (config.owner / cw_ownable).
"""
import argparse, base64, concurrent.futures, json, os, threading, urllib.parse, urllib.request

DEFAULT_LCD = "https://terra-lcd.publicnode.com"


def get(lcd, path):
    req = urllib.request.Request(lcd.rstrip("/") + path, headers={"User-Agent": "TerraContinuityVerifier/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def smart_get(lcd, contract, obj):
    q = base64.b64encode(json.dumps(obj).encode()).decode()
    return get(lcd, f"/cosmwasm/wasm/v1/contract/{contract}/smart/{q}")["data"]


def load_code_hashes_catalog(lcd):
    catalog = {}
    next_key = ""
    try:
        for _ in range(10):
            kp = f"&pagination.key={urllib.parse.quote(next_key)}" if next_key else ""
            res = get(lcd, f"/cosmwasm/wasm/v1/code?pagination.limit=1000{kp}")
            infos = res.get("code_infos") or []
            for info in infos:
                catalog[int(info["code_id"])] = info["data_hash"].lower()
            next_key = (res.get("pagination") or {}).get("next_key") or ""
            if not next_key or not infos:
                break
    except Exception:
        pass
    return catalog


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lcd", default=DEFAULT_LCD)
    ap.add_argument("--limit", type=int, default=0, help="Verify first N contracts (0 = all)")
    ap.add_argument("--workers", type=int, default=8, help="Concurrent LCD requests")
    args = ap.parse_args()

    reg_path = os.path.join(os.path.dirname(__file__), "../registry/contracts.json")
    with open(reg_path) as f:
        reg = json.load(f)
    items = reg["contracts"][: args.limit] if args.limit > 0 else reg["contracts"]

    print(f"Loading code_id checksum catalog from {args.lcd}...", flush=True)
    code_hashes = load_code_hashes_catalog(args.lcd)

    addr_lock = threading.Lock()
    addr_cache = {}

    def classify_addr(addr):
        if not addr:
            return "immutable"
        with addr_lock:
            if addr in addr_cache:
                return addr_cache[addr]
        kind = "unrevealed_account"
        try:
            ci = get(args.lcd, f"/cosmwasm/wasm/v1/contract/{addr}").get("contract_info")
            if ci:
                try:
                    ds = smart_get(args.lcd, addr, {"dump_state": {}})
                    kind = "dao_contract" if ds.get("voting_module") else "wasm_contract"
                except Exception:
                    kind = "wasm_contract"
        except Exception:
            try:
                acc = get(args.lcd, f"/cosmos/auth/v1beta1/accounts/{addr}").get("account") or {}
                pk = (
                    acc.get("pub_key")
                    or (acc.get("base_vesting_account") or {}).get("base_account", {}).get("pub_key")
                    or (acc.get("base_account") or {}).get("pub_key")
                    or {}
                )
                pkt = pk.get("@type") or ""
                if "secp256k1" in pkt:
                    kind = "single_key_secp256k1"
                elif "LegacyAminoPubKey" in pkt:
                    kind = "native_multisig"
            except Exception:
                kind = "uninitialized_account"
        with addr_lock:
            addr_cache[addr] = kind
        return kind

    def probe_owner(addr):
        for payload in ({"config": {}}, {"ownership": {}}):
            try:
                d = smart_get(args.lcd, addr, payload)
                if isinstance(d, dict):
                    cand = d.get("owner") or d.get("gov_contract")
                    if isinstance(cand, str) and cand.startswith("terra1"):
                        return cand
            except Exception:
                pass
        return None

    def check_contract(c):
        ci = get(args.lcd, f"/cosmwasm/wasm/v1/contract/{c['address']}")["contract_info"]
        cid = int(ci["code_id"])
        live_sha = code_hashes.get(cid) or get(args.lcd, f"/cosmwasm/wasm/v1/code/{cid}")["code_info"]["data_hash"].lower()
        live_admin = ci.get("admin") or None
        live_adm_type = classify_addr(live_admin)
        live_owner = probe_owner(c["address"])
        live_own_type = classify_addr(live_owner) if live_owner else None
        ok = (
            (cid == c["code_id"])
            and (live_sha == c["wasm_sha256"])
            and (live_admin == c["wasm_admin"])
            and (live_adm_type == c["wasm_admin_type"])
            and (live_owner == c["config_owner"])
            and (live_own_type == c["config_owner_type"])
        )
        return (c, ok, cid, live_admin, live_adm_type, live_owner, live_own_type)

    print(f"Verifying {len(items)} contracts (code_id, sha256, admin, owner, pubkey types) across {args.workers} workers...", flush=True)
    matched, changed, single_adm, single_own = 0, 0, 0, 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for c, ok, cid, live_admin, live_adm_type, live_owner, live_own_type in pool.map(check_contract, items):
            if live_adm_type == "single_key_secp256k1":
                single_adm += 1
            if live_own_type == "single_key_secp256k1":
                single_own += 1
            if ok:
                matched += 1
            else:
                changed += 1
                print(f"[DRIFT] {c['address']} ({c['label']}): admin={live_admin} ({live_adm_type}), owner={live_owner} ({live_own_type})", flush=True)

    print(
        f"Verified {len(items)} contracts against {args.lcd}: {matched} exact matches, {changed} changed | "
        f"Live single-key wasm_admin={single_adm}/{len(items)}, single-key operational owner={single_own}.",
        flush=True,
    )


if __name__ == "__main__":
    main()
