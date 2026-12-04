# Frontend-Independent Continuity Runbook (`phoenix-1`)

All smart contracts on Terra (`phoenix-1`) execute permissionlessly via validator consensus. **No proprietary website or frontend is required to query balances, unbond liquid-staked tokens, claim matured withdrawals, vote in DAOs, or rotate contract admins.**

Below are direct `terrad` CLI and `curl` commands against public RPC/LCD endpoints (`https://terra-rpc.publicnode.com:443` and `https://terra-lcd.publicnode.com`). Replace quoted placeholder variables (`"terra1..."`, `"my-key-name"`) and verify contract schemas locally before signing.

---

## 1. Direct Liquid Staking Unbonding & Withdrawal (Zero Frontend Needed)

### A. ERIS `ampLUNA` Hub
- **CW20 Token (`ampLUNA`):** `terra1ecgazyd0waaj3g7l9cmy5gulhxkps2gmxu9ghducvuypjq68mq2s5lvsct`
- **Hub Contract (`code_id 2726`):** `terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk`

1. **Query your `ampLUNA` balance (`micro-units`, 6 decimals):**
   ```bash
   ADDR="terra1youraddresshere"
   Q=$(printf '{"balance":{"address":"%s"}}' "$ADDR" | base64 | tr -d '\n')
   curl -s "https://terra-lcd.publicnode.com/cosmwasm/wasm/v1/contract/terra1ecgazyd0waaj3g7l9cmy5gulhxkps2gmxu9ghducvuypjq68mq2s5lvsct/smart/$Q"
   ```

2. **Queue an unbond (`CW20 Send` hook `{"queue_unbond":{}}` to the Hub — permissionless):**
   ```bash
   # Example: 100 ampLUNA = 100000000 micro-ampLUNA
   WALLET_KEY="my-wallet-key"
   HOOK=$(printf '{"queue_unbond":{}}' | base64 | tr -d '\n')
   MSG=$(printf '{"send":{"contract":"terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk","amount":"100000000","msg":"%s"}}' "$HOOK")
   terrad tx wasm execute terra1ecgazyd0waaj3g7l9cmy5gulhxkps2gmxu9ghducvuypjq68mq2s5lvsct "$MSG" \
     --from "$WALLET_KEY" --chain-id phoenix-1 --node https://terra-rpc.publicnode.com:443 \
     --gas auto --gas-adjustment 1.3 --gas-prices 0.015uluna
   ```

3. **Check pending unbond requests & claim matured LUNA (`withdraw_unbonded` — permissionless):**
   ```bash
   Q=$(printf '{"unbond_requests_by_user":{"user":"%s"}}' "$ADDR" | base64 | tr -d '\n')
   curl -s "https://terra-lcd.publicnode.com/cosmwasm/wasm/v1/contract/terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk/smart/$Q"

   terrad tx wasm execute terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk '{"withdraw_unbonded":{}}' \
     --from "$WALLET_KEY" --chain-id phoenix-1 --node https://terra-rpc.publicnode.com:443 \
     --gas auto --gas-adjustment 1.3 --gas-prices 0.015uluna
   ```

*(Timing note: `submit_batch` is callable permissionlessly once `epoch_period` elapses to initiate chain-level unbonding; after the network `unbond_period` completes, `reconcile` processes matured delegations before `withdraw_unbonded` disburses LUNA.)*

### B. Backbone Labs `bLUNA` Hub
- **CW20 Token (`bLUNA`, `code_id 88`):** `terra17aj4ty4sz4yhgm08na8drc0v03v2jwr3waxcqrwhajj729zhl7zqnpc0ml`
- **Hub Contract (`code_id 3116`):** `terra1l2nd99yze5fszmhl5svyh5fky9wm4nz4etlgnztfu4e8809gd52q04n3ea`

*(Schema note: Confirm CW20 `token_info` decimals and `code_id 3116` Steak-derived query/execute variants via LCD before broadcasting.)*

1. **Query `token_info` and `bLUNA` balance:**
   ```bash
   ADDR="terra1youraddresshere"
   TI=$(printf '{"token_info":{}}' | base64 | tr -d '\n')
   curl -s "https://terra-lcd.publicnode.com/cosmwasm/wasm/v1/contract/terra17aj4ty4sz4yhgm08na8drc0v03v2jwr3waxcqrwhajj729zhl7zqnpc0ml/smart/$TI"

   Q=$(printf '{"balance":{"address":"%s"}}' "$ADDR" | base64 | tr -d '\n')
   curl -s "https://terra-lcd.publicnode.com/cosmwasm/wasm/v1/contract/terra17aj4ty4sz4yhgm08na8drc0v03v2jwr3waxcqrwhajj729zhl7zqnpc0ml/smart/$Q"
   ```

2. **Queue an unbond & claim matured LUNA after `unbond_period`:**
   ```bash
   WALLET_KEY="my-wallet-key"
   HOOK=$(printf '{"queue_unbond":{}}' | base64 | tr -d '\n')
   MSG=$(printf '{"send":{"contract":"terra1l2nd99yze5fszmhl5svyh5fky9wm4nz4etlgnztfu4e8809gd52q04n3ea","amount":"100000000","msg":"%s"}}' "$HOOK")
   terrad tx wasm execute terra17aj4ty4sz4yhgm08na8drc0v03v2jwr3waxcqrwhajj729zhl7zqnpc0ml "$MSG" \
     --from "$WALLET_KEY" --chain-id phoenix-1 --node https://terra-rpc.publicnode.com:443 \
     --gas auto --gas-adjustment 1.3 --gas-prices 0.015uluna

   # After unbond_period matures, claim LUNA from the bLUNA Hub:
   terrad tx wasm execute terra1l2nd99yze5fszmhl5svyh5fky9wm4nz4etlgnztfu4e8809gd52q04n3ea '{"withdraw_unbonded":{}}' \
     --from "$WALLET_KEY" --chain-id phoenix-1 --node https://terra-rpc.publicnode.com:443 \
     --gas auto --gas-adjustment 1.3 --gas-prices 0.015uluna
   ```

---

## 2. Pulling & Hashing On-Chain `.wasm` Bytecode by `code_id`

Because every uploaded contract binary is stored directly in `phoenix-1` consensus state, any node operator or auditor can fetch and verify deployed `.wasm` binaries without relying on external hosting:

```bash
CODE_ID=2726
curl -s "https://terra-lcd.publicnode.com/cosmwasm/wasm/v1/code/$CODE_ID" \
  | python3 -c 'import sys,json,base64,hashlib; d=json.load(sys.stdin); raw=base64.b64decode(d["data"]); cid=d["code_info"]["code_id"]; open(f"code_{cid}.wasm","wb").write(raw); print("SHA256:", hashlib.sha256(raw).hexdigest())'
```

---

## 3. Contract Admin & Ownership Handover Checklist (`MsgUpdateAdmin`)

Rotating `contract_info.admin` from a single-key `secp256k1` account to a multi-signer DAO or CW3 multisig requires **zero contract downtime** and **zero state migration**:

```bash
CONTRACT_ADDR="terra1contractaddresshere"
NEW_ADMIN_ADDR="terra1newmultisigordaoaddresshere"
CURRENT_ADMIN_KEY="current-admin-key"

terrad tx wasm set-contract-admin "$CONTRACT_ADDR" "$NEW_ADMIN_ADDR" \
  --from "$CURRENT_ADMIN_KEY" --chain-id phoenix-1 --node https://terra-rpc.publicnode.com:443 \
  --gas 200000 --gas-prices 0.015uluna --generate-only > unsigned_handover.json
```

For contracts that additionally store an internal operational owner in contract storage, transfer **both** `wasm_admin` (`MsgUpdateAdmin`) and the contract-level owner. When `<NEW_MULTISIG_OR_DAO>` is a DAO DAO core contract or CW3 multisig rather than an EOA wallet, step 2 (`accept_ownership` / `claim_ownership`) must be proposed, passed, and executed as a `WasmMsg::Execute` governance proposal from that DAO/CW3 contract:
- **Steak & ERIS Hubs / `Eris Amp Z` (`code 2726`, `2790`, `2791`, `3116`, `3242`, `3418`, `3801` — `config.owner`):**
  1. From current owner: `'{"transfer_ownership":{"new_owner":"terra1newmultisigordaoaddress"}}'`
  2. Executed by new DAO/CW3 multisig: `'{"accept_ownership":{}}'`
- **`cw_ownable` Contracts (e.g., `ve3-global-config` `terra1hwxg6s732eparz3ys7sa4t5f64ngpd2w8syrca6z7ckv3fs9uqnsvrpcqa`, `votion_global_config`, `util_global_config`, `ERIS Oracle` — `ownership.owner`):**
  1. From current owner: `'{"update_ownership":{"transfer_ownership":{"new_owner":"terra1newmultisigordaoaddress"}}}'`
  2. Executed by new DAO/CW3 multisig: `'{"update_ownership":"accept_ownership"}'`
- **Voting-Escrow / Gauge Contracts (`code 1163`, `1164`, `2686`, `4090`):** Propose via `propose_new_owner` and execute `claim_ownership` from the recipient DAO/CW3 contract; verify each `code_id`'s `ExecuteMsg` schema before broadcasting.
