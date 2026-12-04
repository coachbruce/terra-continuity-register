#!/usr/bin/env python3
"""Zero-dependency parallel CLI verifier for registry/contracts.json against any phoenix-1 LCD.
Verifies chain_id == 'phoenix-1', reports current block height, and checks code_id, wasm_sha256
(via code_info or --download-wasm byte hashing), wasm_admin, pubkey/contract type, and operational
owner (config.owner / cw_ownable), distinguishing MATCH, DRIFT, and ERROR and exiting non-zero on failure.
"""
import argparse, base64, concurrent.futures, hashlib, json, os, sys, threading, urllib.error, urllib.parse, urllib.request

DEFAULT_LCD = "https://terra-lcd.publicnode.com"
UA = "Mozilla/5.0 (compatible; CosmosLCDClient/1.0)"


def get_json(lcd, path):
    req = urllib.request.Request(lcd.rstrip("/") + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def smart_get(lcd, contract, obj):
    q = base64.b64encode(json.dumps(obj).encode()).decode()
    return get_json(lcd, f"/cosmwasm/wasm/v1/contract/{contract}/smart/{q}")["data"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lcd", default=DEFAULT_LCD)
    ap.add_argument("--limit", type=int, default=0, help="Verify first N contracts (0 = all)")
    ap.add_argument("--workers", type=int, default=8, help="Concurrent LCD requests")
    ap.add_argument("--download-wasm", action="store_true", help="Download raw .wasm bytes per code_id and compute SHA-256 locally")
    args = ap.parse_args()

    # 1. Verify chain_id and fetch current block height
    try:
        latest = get_json(args.lcd, "/cosmos/base/tendermint/v1beta1/blocks/latest")
        header = (latest.get("block") or {}).get("header") or {}
        chain_id = header.get("chain_id")
        height = header.get("height")
        block_time = header.get("time")
        if chain_id != "phoenix-1" or not height or not str(height).isdigit() or int(height) <= 0:
            print(f"[ERROR] Invalid header chain_id={chain_id!r} height={height!r}", file=sys.stderr)
            sys.exit(2)
        print(f"Connected to {args.lcd} | chain_id={chain_id} | live_height={height} ({block_time})", flush=True)
    except Exception as e:
        print(f"[ERROR] Failed to verify chain header from {args.lcd}: {e}", file=sys.stderr)
        sys.exit(2)

    reg_path = os.path.join(os.path.dirname(__file__), "../registry/contracts.json")
    with open(reg_path) as f:
        reg = json.load(f)
    items = reg["contracts"][: args.limit] if args.limit > 0 else reg["contracts"]

    wasm_lock = threading.Lock()
    wasm_cache = {}
    if not args.download_wasm:
        next_key = ""
        for _ in range(10):
            kp = f"&pagination.key={urllib.parse.quote(next_key)}" if next_key else ""
            res = get_json(args.lcd, f"/cosmwasm/wasm/v1/code?pagination.limit=1000{kp}")
            infos = res.get("code_infos") or []
            for info in infos:
                wasm_cache[int(info["code_id"])] = info["data_hash"].lower()
            next_key = (res.get("pagination") or {}).get("next_key") or ""
            if not next_key or not infos:
                break
    addr_lock = threading.Lock()
    addr_cache = {}

    def get_code_sha256(cid):
        with wasm_lock:
            if cid in wasm_cache:
                return wasm_cache[cid]
        res = get_json(args.lcd, f"/cosmwasm/wasm/v1/code/{cid}")
        if args.download_wasm:
            raw = base64.b64decode(res["data"])
            digest = hashlib.sha256(raw).hexdigest()
        else:
            digest = res["code_info"]["data_hash"].lower()
        with wasm_lock:
            wasm_cache[cid] = digest
        return digest

    def _grpc_msg(he):
        try:
            data = json.loads(he.read().decode("utf-8", errors="ignore"))
            if isinstance(data, dict) and isinstance(data.get("message"), str):
                return data["message"].lower()
        except Exception:
            pass
        return ""

    def _is_wasm_query_unsupported(he):
        if he.code not in (400, 500):
            return False
        msg = _grpc_msg(he)
        return any(tok in msg for tok in ("error parsing into type", "unknown variant", "query wasm contract failed"))

    def classify_addr(addr):
        if not addr:
            return "immutable"
        with addr_lock:
            if addr in addr_cache:
                return addr_cache[addr]
        kind = None
        try:
            ci = get_json(args.lcd, f"/cosmwasm/wasm/v1/contract/{addr}").get("contract_info")
            if not ci:
                raise RuntimeError(f"Missing contract_info for {addr}")
            try:
                ds = smart_get(args.lcd, addr, {"dump_state": {}})
                kind = "dao_contract" if (isinstance(ds, dict) and ds.get("voting_module")) else "wasm_contract"
            except urllib.error.HTTPError as he:
                if _is_wasm_query_unsupported(he):
                    kind = "wasm_contract"
                else:
                    raise
        except urllib.error.HTTPError as he:
            msg = _grpc_msg(he)
            if he.code in (400, 404, 500) and ("not found" in msg or "no such contract" in msg):
                try:
                    acc = get_json(args.lcd, f"/cosmos/auth/v1beta1/accounts/{addr}").get("account") or {}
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
                    else:
                        kind = "unrevealed_account"
                except urllib.error.HTTPError as he2:
                    msg2 = _grpc_msg(he2)
                    if he2.code == 404 and "not found" in msg2:
                        kind = "uninitialized_account"
                    else:
                        raise
            else:
                raise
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
            except urllib.error.HTTPError as he:
                if _is_wasm_query_unsupported(he):
                    continue
                raise
        return None

    def check_contract(c):
        try:
            ci = get_json(args.lcd, f"/cosmwasm/wasm/v1/contract/{c['address']}")["contract_info"]
            cid = int(ci["code_id"])
            live_sha = get_code_sha256(cid)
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
            return ("MATCH" if ok else "DRIFT", c, cid, live_admin, live_adm_type, live_owner, live_own_type, None)
        except Exception as e:
            return ("ERROR", c, None, None, None, None, None, str(e))

    matched, drifted, errors, single_adm, single_own = 0, 0, 0, 0, 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for status, c, cid, live_admin, live_adm_type, live_owner, live_own_type, err in pool.map(check_contract, items):
            if live_adm_type == "single_key_secp256k1":
                single_adm += 1
            if live_own_type == "single_key_secp256k1":
                single_own += 1
            if status == "MATCH":
                matched += 1
            elif status == "DRIFT":
                drifted += 1
                print(f"[DRIFT] {c['address']} ({c['label']}): code={cid}, admin={live_admin} ({live_adm_type}), owner={live_owner} ({live_own_type})", flush=True)
            else:
                errors += 1
                print(f"[ERROR] {c['address']} ({c['label']}): {err}", flush=True)

    print(
        f"Summary ({len(items)} contracts at live height {height}): {matched} MATCH, {drifted} DRIFT, {errors} ERROR | "
        f"Live single-key wasm_admin={single_adm}/{len(items)}, single-key operational owner={single_own}.",
        flush=True,
    )
    sys.exit(0 if (drifted == 0 and errors == 0) else 1)


if __name__ == "__main__":
    main()
