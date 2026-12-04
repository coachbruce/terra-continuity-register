# terra-continuity-register

Reproducible smart-contract control-surface inventory, bytecode digest register, and frontend-independent CLI continuity runbook for Terra (`phoenix-1`).

## Key Findings at Block `24,035,326` (`2026-12-03`)
- **`84`** deployed `phoenix-1` contracts inventoried across liquid staking hubs, voting-escrow/vAMP gauges, foundation/subDAO treasuries, liquidity gauges, and DeFi applications.
- **`64` of `84` (`76.2%`)** carry a verified single-key `secp256k1` CosmWasm migrate `admin` (note: off-chain MPC/TSS custody, if any, produces a standard `secp256k1` signature and is indistinguishable from a single-person wallet on-chain).
- **`21`** expose a verified single-key `secp256k1` operational owner (`config.owner` or `cw_ownable` `ownership.owner`).
- **`2` of `84`** match published `.wasm` artifact digests in `erisprotocol/contracts-terra` `artifacts/checksums.txt` (`eris_ampz.wasm` at `code_id 3801` and `eris_gov_voting_escrow.wasm` at `code_id 4090`).

## Contents
- **[`REGISTRY.md`](./REGISTRY.md)** — Human-readable control-surface table across all `84` contracts.
- **[`registry/contracts.json`](./registry/contracts.json)** — Machine-readable inventory (`address`, `code_id`, `wasm_sha256`, `wasm_admin`, `min_keys_to_migrate` [`null` where immutable or unenumerated contract], `config_owner`, `in_eris_code_scope` [boolean flag indicating contracts within the ERIS Terra liquid-staking/arb/vAMP family], `published_checksum_entry`).
- **[`RUNBOOK.md`](./RUNBOOK.md)** — Direct `terrad` CLI & `curl` procedures to query balances, unbond/withdraw from `ampLUNA` and `bLUNA` hubs without any website, fetch and hash on-chain `.wasm` binaries by `code_id`, and prepare `MsgUpdateAdmin` and `transfer_ownership` / `cw_ownable` continuity handovers.
- **[`scripts/verify_registry.py`](./scripts/verify_registry.py)** — Zero-dependency parallel Python 3 verifier (`python3 scripts/verify_registry.py [--download-wasm]`) that verifies chain ID (`phoenix-1`), current block height, `code_id`, `wasm_sha256`, `wasm_admin`, `secp256k1` pubkey type, and operational owner (`config.owner` / `cw_ownable`) against any `phoenix-1` LCD node, exiting non-zero on any drift or query error.

## Non-Affiliation Notice
Independent community governance research; not affiliated with, endorsed by, or operated on behalf of Terraform Labs, Phoenix Foundation, Phoenix Directive, ERIS Protocol, Backbone Labs, Creda, Votion, Astroport, or DAO DAO. All protocol names and contract labels are used strictly for nominative identification of public smart contracts on Terra (`phoenix-1`).

See [`DISCLOSURE.md`](./DISCLOSURE.md) and [`CORRECTIONS.md`](./CORRECTIONS.md). Licensed under MIT.
