# Terra (`phoenix-1`) Smart-Contract Continuity Register

- **Verified Block Height:** `24,035,326` (`2026-12-03T20:35:33.146506255Z`)
- **Inclusion Scope:** `84` active Terra (`phoenix-1`) governance, treasury, liquid staking (`ampLUNA`, `bLUNA`, Alliance/MOAR/CAPA hubs), voting-escrow/gauge (`ve3-*`, `vAMP`), and ecosystem DeFi contracts (`Votion`, `Creda`, `Estima`, `Capapult`, `Astroport` generator proxies).
- **Single-Key `secp256k1` Wasm Migrate Admins:** `64` of `84` (`76.2%`)
- **DAO / Multi-Sig Wasm Migrate Admins:** `14`
- **CW3 / Governance Contract Wasm Migrate Admins:** `4`
- **Immutable (`admin: null`):** `2`
- **Contracts Exposing Single-Key Operational Owner (`config.owner` / `cw_ownable`):** `21`
- **Matched in `erisprotocol/contracts-terra` `artifacts/checksums.txt`:** `1` (`eris_ampz.wasm`)

## Contract Control-Surface Table

| Label | Contract Address | Code ID | Wasm `SHA-256` (prefix) | Wasm Migrate Admin | Min Keys (Migrate) | Operational Owner (`config` / `cw_ownable`) | `erisprotocol/contracts-terra` `checksums.txt` |
| :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| `Eris Liquid Staking Hub` | `terra10788fkzah89xrdm27zkj5yvhj9x3494lxawzm5qq3vvxcqz2yzaqyd3enk` | `2726` | `97ce00513d6913bc…` | DAO (Phoenix Directive Stewardship) | 3 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `Eris Alliance Staking Hub` | `terra10j3zrymfrkta2pxe0gklc79gu06tqyuy8c3kh6tqdsrrprsjqkrqzfl4df` | `2790` | `28cb49f0e78f41c9…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `estima_dex_router` | `terra10khfhly6mk86h0ethcpzepd07ahp83dhvr9sgxqpsswy9qx46lfqey5avn` | `4009` | `51827cc29ed82623…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `votion_global_config` | `terra10w483g9fz7lt3p52uyzhkdlcyylg8pq4ww6h3v3ww6qt9ekfw3rskk6jrq` | `3675` | `beb0bed33f177078…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `Eris Liquid Staking Hub` | `terra12ekf6wled3367m5ph2w3pg6qr8y8ke7vlf0j7t9rvpcn3g3g4w7s6lmru2` | `2985` | `570287726d91374d…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `arbluna-max` | `terra13aae4futz6jk7hmdv0gwm2xs6p4nxv4xwz5tc0c2vt4960u4j6jqpqmye9` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `DAO DAO DAO (1731708483601)` | `terra13d2su93nft606zw76tuvu8wm3zjmnsqgemwkh8c7d67n66ar3tjspnjq9a` | `3330` | `ed7191fff503f742…` | DAO (Backbone Labs Maintenance Division) | 3 | — | N/A (separate protocol repo) |
| `creda_liquidator` | `terra14452q6ypfn7xaque0hu8y9420xwu3y9gq7zw8f9rc82tx7rk2hlq8a7ca3` | `3997` | `db3fd14bb0b21d55…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-asset-staking` | `terra14mmvqn0kthw6sre75vku263lafn5655mkjdejqjedjga4cw0qx2qlf4arv` | `4038` | `814ad478aa883d23…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1796009949588)` | `terra14ur8gnhg9ef85j2mqfvslnc5upphlvuctq0umkps4j2cmx4hx6wsv67pq6` | `3594` | `5d078fc9aec04df1…` | DAO (ERIS Community Admin Multi-Sig) | 3 | — | N/A (separate protocol repo) |
| `dao-voting-cw4_1722847162996` | `terra15ghc7m0nqc6xmwwtwhdgrkhyr798sw9ueywthgdpgfx3eqfqcgys0nnh4d` | `2643` | `98aa4ccfdcd093d7…` | DAO (Phoenix Directive Stewardship) | 3 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1728203518373)` | `terra15l7567hhxttv2k5enmu4k8uez8e3cx3sxqfg6fsq4zzuwuzy2fqsjq00gr` | `3184` | `624562d70d0010be…` | DAO (Phoenix Directive Veto Multi-Sig) | 4 | — | N/A (separate protocol repo) |
| `bot` | `terra15tjchjcvu672jx7grfcunev3feyvp9w6lwdrkkg9whrzavz54dqsjzars2` | `2904` | `b9c0844a698ac993…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `arbluna-12` | `terra163jnveun52hxv2kg4ys9a28h20trmccr98tnrvr92snn6yzdeg7qd9zj9l` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `dao-proposal-single_1722847162996` | `terra1660g9mle5kfsq8c0p4k4hgr9ujdyr3m48c22cawy0akr98rmwksqehqnup` | `2642` | `ea258a367c818c7e…` | DAO (Phoenix Directive Stewardship) | 3 | — | N/A (separate protocol repo) |
| `incentive_distributor` | `terra16jhm0w4n28cc7rjvljk8mweql46mlhheq5f7p5ekgc2vvkq4nhgqpxh0e7` | `4017` | `47407676e7d58a5d…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-connector-alliance` | `terra16l43xt2uq09yvz4axg73n8rtm0qte9lremdwm6ph0e35r2jnm43qnl8h53` | `3120` | `b49ca398f084614b…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `phoenix_treasury` | `terra16st8yfprkdl06kccktshd3p2vccq93xcn9mkhjl8s4jumyjtd4kqye0me5` | `3347` | `65caae5710378845…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `arbluna-1` | `terra16xzky47caqc3krsxpla58m36ttxcjty3zpp92344m2tere5t26ysuxkjuj` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `Eris Fee Collector` | `terra174atr959egpkxjnszzghml29e34drymq40p3ls9dmrsvum8ca3uq9ulvvn` | `2037` | `ee219cbb8effbadc…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `boneLuna` | `terra17aj4ty4sz4yhgm08na8drc0v03v2jwr3waxcqrwhajj729zhl7zqnpc0ml` | `88` | `f9bb961bc525c0fa…` | Contract (Backbone Labs Gravedigger Msig) | — | — | N/A (separate protocol repo) |
| `ERIS Oracle` | `terra17jmtlvhhajv7u5zv38tpgghe4uhynsk2e5jsqy6k6jv5pavwgfgqkr7cv3` | `1486` | `da241ded19f8f58d…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `apollo-safe-create-cw3` | `terra1865jh4k8783l7jewnjhfmjc0hnu69yl5ve092xyqc4zekdqt44ss8phq83` | `9` | `08f742a5937222b1…` | No wasm admin (immutable) | 0 | — | N/A (separate protocol repo) |
| `Eris CAPA Staking Hub` | `terra186rpfczl7l2kugdsqqedegl4es4hp624phfc7ddy8my02a4e8lgq5rlx7y` | `3418` | `2a5a16132f00a22f…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `DAO DAO DAO (1790091863192)` | `terra19gzq28ktdwsvkqzrr02u705a07hjwqmxse76552x7azxuwsej4nsm200yj` | `3594` | `5d078fc9aec04df1…` | DAO (Astroport - Contributors) | 2 | — | N/A (separate protocol repo) |
| `phoenix_axelar_recovery` | `terra19v058dytxxwdwada9zla0v7my9kjr5z4dtqp9efzn96q79uxdersl7wy9g` | `3347` | `65caae5710378845…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `util_global_config` | `terra1af3xzx9qg9fgarjtk6zh7042v5gq6kph5wuc8zurqw53enra29xssktdnp` | `4006` | `a494c0e156758db8…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `vAMP ampLUNA Gauge` | `terra1aumv9uyv2ltf8upsf88338ctf922q439a0v2tpss5s2j9g0j8zzsrtq9t2` | `1163` | `d78c7da5a03cca2d…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `ve3-asset-staking` | `terra1awq6t7jfakg9wfjn40fk3wzwmd57mvrqtt3a39z9rmet7wdjj3ysgw3lpa` | `4038` | `814ad478aa883d23…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `apollo-safe-create-cw3` | `terra1cddmq5gaej45j8dh87c8sksrw3acdj6jsdzdyf2gz6jsjwr6r8uqz93pwl` | `9` | `08f742a5937222b1…` | No wasm admin (immutable) | 0 | — | N/A (separate protocol repo) |
| `Generator Proxy to LION DAO` | `terra1chdtp8z4wcu3g3g2qqdame8a5jjt0jvnajgux54h5udgp3gx6dqs5ylcxh` | `187` | `a5b5ec6a61b6b7dc…` | Contract (Astroport Assembly) | — | — | N/A (separate protocol repo) |
| `ERIS MOAR Hub` | `terra1dndhtdr2v7ca8rrn67chlqw3cl3xhm3m2uxls62vghcg3fsh5tpss5xmcu` | `2791` | `afacbc7909ff727a…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `ampluna-12` | `terra1dr7mv4w6chznedhp7uw6ntz9zjj4hxcdga2lmenlfuj35vmwpf0qhnzm5p` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `Generator Proxy to Capapult SOLID-ampLUNA` | `terra1e3srjnr73vjpycfd0vdfnj6kmuas4mf947ux6zl9enl26580l76s9jzm74` | `187` | `a5b5ec6a61b6b7dc…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Eris Liquid Staking Token` | `terra1ecgazyd0waaj3g7l9cmy5gulhxkps2gmxu9ghducvuypjq68mq2s5lvsct` | `12` | `2515a4c5ee20b0c8…` | Contract (apollo-safe-create-cw3) | — | — | Not in 5-entry `checksums.txt` |
| `Vote-escrowed ampLUNA` | `terra1ep7exp42jjtwgjly36y4vgylz82fplnjwpkz95wljzwfald8zwwqggsdzz` | `4090` | `dcb364441171cbf1…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `Capapult SOLID-ampLUNA LP Staking` | `terra1ep7rzvxfw3nz7lfj0ux2emam37wx60jkrlmvkzn2t3cqkxt0uzkq8gann8` | `180` | `626fc6baedb28534…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Note Terra-Migaloo` | `terra1euhckzh8rs2sk5gc7z0t472fz7cmxt6wnwgl784t5npggwsmxemqq43uf7` | `1485` | `7ac7947912f11de3…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `LION DAO LP Staking` | `terra1ffeg5l5wnggpzw6k8wlmcsgsv47v0n4mqu60xwq32cm4jmq47sqq8ksnyk` | `180` | `626fc6baedb28534…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1733304870780)` | `terra1fnyxf85yd7z5wvwa2fxxspynh40ex9ajlgjr4dg7s9f6rhjma0uqfqr650` | `3330` | `ed7191fff503f742…` | DAO (Phoenix Directive Stewardship) | 3 | — | N/A (separate protocol repo) |
| `arbluna-max-claiming` | `terra1g0g68yfgw5wfmk40gaf7fenjenrk66hcxw7a9uwe8nqxmxq0xcds3pgens` | `4051` | `8463d28acfa67b57…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `ve3-asset-gauge` | `terra1hfksrhchkmsj4qdq33wkksrslnfles6y2l77fmmzeep0xmq24l2smsd3lj` | `3436` | `3c7ccde810e6670e…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-global-config` | `terra1hwxg6s732eparz3ys7sa4t5f64ngpd2w8syrca6z7ckv3fs9uqnsvrpcqa` | `3121` | `99bebb1ea63e2eca…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `Eris Liquid Staking Hub` | `terra1j35ta0llaxcf55auv2cjqau5a7aee6g8fz7md7my7005cvh23jfsaw83dy` | `2790` | `28cb49f0e78f41c9…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `Capapult LUNA-CAPA LP Staking` | `terra1jevqdkhz0347k5swtq0je76vjum5vtn8szsyv6tk3pqj57u43crqyevz3d` | `180` | `626fc6baedb28534…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Eris Amp Z` | `terra1kgqwwdyg0sq05tjl34qh48ewu6ln3q0ds63hl87tjdrp80e5s0yqt6rp48` | `3801` | `dc23d63ee3de1039…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1q0vny4…` (single_key_secp256k1) | Matched (`eris_ampz.wasm`) |
| `DAO DAO DAO (1763105385365)` | `terra1kzkrm2a8qquer9dgztg4a3fvhh8d7fudsd7ualae843wsv9plhksv8ea3g` | `3594` | `5d078fc9aec04df1…` | DAO (Terra Liquidity Deployment Multi-Sig) | 3 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1737134517854)` | `terra1l0ny38guhwrzczesgvk2zwj7xcen63jzmpusjv9hemvua9vptcyqwqy7pl` | `3330` | `ed7191fff503f742…` | DAO (Phoenix Directive Stewardship) | 3 | — | N/A (separate protocol repo) |
| `boneLunaLSD` | `terra1l2nd99yze5fszmhl5svyh5fky9wm4nz4etlgnztfu4e8809gd52q04n3ea` | `3116` | `ced9a372d8e79d9f…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1ynzx38…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `ampluna-1` | `terra1mzelg87h36y6wvtgj6fh9s4crgx9acw63l3zc6f9px6pc5f8h8lqs0sux0` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `usdc.inj-transmuter` | `terra1p3sea2vjewtr9ap4hv7nc75k5jc852ftf0w5u06wsk420y5urc9s9xtxdj` | `4036` | `595d13688f8df603…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1k9j8rc…` (wasm_contract) | N/A (separate protocol repo) |
| `bot` | `terra1pqv6pwe8s065mspnxjhdymevqfhx797rl7j8j8jzshutqlmk9eeskk5r38` | `2986` | `67b39a433671867b…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `DAO DAO DAO (1796176439420)` | `terra1pu3hcsqs4y5v5dxtw2lt6z8kmpjpa99dn60f5397fyy0ge29k7nq90t664` | `3594` | `5d078fc9aec04df1…` | DAO (Chain Owned Liquidity) | 3 | — | N/A (separate protocol repo) |
| `Capapult SOLID-axlUSDC LP Staking` | `terra1q0xxntsv7atf87sjx28lpzwhda0cwtz34ppw0lv22vpsul3vwquqxv8j6u` | `180` | `626fc6baedb28534…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Vote-escrow ampROAR` | `terra1q33xvxt03ds6rsrk9p7dzaz4540s5q995gmt8dp3u47smaw292jqrmpxgd` | `2686` | `4f66296991991d00…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `ve3-zapper` | `terra1qdjsxsv96aagrdxz83gwtjk8qvf2mrg4y8y3dqjxg556lm79pg5qdgmaxl` | `3845` | `2ec66c22ad202992…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-asset-staking` | `terra1qdz5qgafx88kp5mf6m2tah8742g4u5g2cek0m3jrgssexexk7g4qw6e23k` | `4038` | `814ad478aa883d23…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Generator Proxy to Capapult LUNA-CAPA` | `terra1s3zlu0xsdwa9f8sy0tnudw7vmnz5fakt738fg93phv2lp0nzu4gslz44yg` | `187` | `a5b5ec6a61b6b7dc…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `util_global_config` | `terra1skhnhcj653zfkqzd4txcashg0qu4v0vnpckeztgmsm46cqn33lhsxyej6c` | `3745` | `d77f1bc1601df865…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | N/A (separate protocol repo) |
| `Eris Fee Collector` | `terra1tqnwsvl6pd7xqem7e7yfgs3dkgew8wy3j8h8ejmhgajupygeg8zqg2zkgj` | `2037` | `ee219cbb8effbadc…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `ve3-bribe-manager` | `terra1tuuwm8yrj54qeg0c8xu00aha9ryatyhtczq8qq2q8tntuw0auzas9037wh` | `3494` | `6042437ed4effd02…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1790351192978)` | `terra1txh3xyk0yzkhwzwckzh8sswlywrhrvkr2fe97rfmxvt6d2yzjznsynrqnq` | `3594` | `5d078fc9aec04df1…` | DAO (Astroport - Contributors) | 2 | — | N/A (separate protocol repo) |
| `ve3-connector-alliance` | `terra1u72y7gppxrsncctvgfyqduv3md6pgq77pqhz9rxgwl3dqgye00cq7vmf8u` | `3120` | `b49ca398f084614b…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `DAO DAO DAO (1724073222781)` | `terra1uh34jacuacgzlc7tmd99txafk29g22zqkdervya9nktzhu2q3hlsenfcyq` | `2635` | `cf70918a88a9e065…` | DAO (Terra Recovery Multi-Sig) | 4 | — | N/A (separate protocol repo) |
| `ve3-voting-escrow` | `terra1uqhj8agyeaz8fu6mdggfuwr3lp32jlrx5hqag4jxexde92rzkamq3l62zg` | `3694` | `35fb6b70d887e3b6…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Prop Gauge` | `terra1uvv5rs7jl9ugf65k3qvsc9fyt5djcuh2fnwgk37xjea0975ud07qmygr5d` | `2421` | `6c84d5b4b4a3ccfb…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `ve3-asset-staking` | `terra1v399cx9drllm70wxfsgvfe694tdsd9x96p9ha36w7muffe4znlusqswspq` | `4038` | `814ad478aa883d23…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ampluna-max` | `terra1v7aw9eartqrjrhwd6c7hkmlkspcy5q4tvc07gjmvzqezk3fttr4s3mffyz` | `3677` | `f06c1eaf363f4195…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `ERIS ampROAR Hub` | `terra1vklefn7n6cchn0u962w3gaszr4vf52wjvd4y95t2sydwpmpdtszsqvk9wy` | `3242` | `fecc289377a117d8…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `estima_dex_factory` | `terra1vvpxh6ags8ejp8wdah8jm8uwlckktmkkjyvva74yu8yefaza0uyqsdaygq` | `4020` | `a13ae297e976a98a…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `estima_prediction_factory` | `terra1wfldcz4t7egxlz6vy9lsrtaxkkhhc5hdngfxcxtt4k4544a9kzwsxssr9p` | `4012` | `13c5f26fa3a0b885…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `creda_oracle` | `terra1wj56ld9e9tuuw6qqr8m5ac8h953te65jcxz7c0dgekrud8lxwjgqryuwg3` | `3843` | `16af6ea249def8d4…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-connector-alliance` | `terra1x8v9fujf3c78q2we23x0vgzmxgtt0hgvuvfsxy4w3ar9kcua4c6qqcnhyh` | `3120` | `b49ca398f084614b…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `creda_pair_proxy` | `terra1xe8l9acmx09r0k8j9knjeh8uje80wke7fjrx74w4qpud8y6fy57qckrrmj` | `3844` | `58d985f62be733f7…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ampluna-max-claiming` | `terra1xjusp8m8vzj9lgzj9guddfdfmsxaz8mhukmc6ffyvzc89usqjvts09nxcs` | `4051` | `8463d28acfa67b57…` | Single-key account (secp256k1 pubkey verified) | 1 | — | Not in 5-entry `checksums.txt` |
| `Generator Proxy to Capapult SOLID-axlUSDC` | `terra1xmrywqgwprf6elkvl3tnnq53hle8y6aqatnmsznh0gfplelq3qdsj7xh86` | `187` | `a5b5ec6a61b6b7dc…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `estima_prediction_router` | `terra1y5hz7u6j85jgnj6sw7x8mkvq2upwrjrfljpmkhsvyg5geqgepq2q58yv5x` | `4014` | `162ad82316093a07…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `creda_portfolio` | `terra1y6hfmr3lxxj6srduhlfz96x7sga2984pr757a0nrfuqxa9rqxapqcjv4zz` | `3995` | `5346b4e3ad03e2ab…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-connector-alliance` | `terra1ym2495f63mdx63tu96085x2vf3xpy9z9k5urxwhvmf9jldm99q5qr4q6n8` | `3120` | `b49ca398f084614b…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Prop Gauge` | `terra1z0cxlq62a9dsjhz7g7hhgpuplcl32c0qeckhm9jyggln0rxq6z8syesq8j` | `1164` | `352ecfff841daf94…` | Single-key account (secp256k1 pubkey verified) | 1 | `terra1kefa2z…` (single_key_secp256k1) | Not in 5-entry `checksums.txt` |
| `DAO DAO DAO (1755770735668)` | `terra1zfd09ncxfusp0eh3wg3w8kvyaserf8gng8tzq42mv778elgqxzqq2r6ndt` | `3594` | `5d078fc9aec04df1…` | DAO (Phoenix Directive Stewardship) | 3 | — | N/A (separate protocol repo) |
| `Lion DAO CL LP Staking` | `terra1zhul64nwhldj756gtu7qmp5fdu6f2l0p5rmh4pquxhldw800e8fsqjrle7` | `180` | `626fc6baedb28534…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `ve3-asset-compounding` | `terra1zly98gvcec54m3caxlqexce7rus6rzgplz7eketsdz7nh750h2rqvu8uzx` | `3778` | `4120ac0514461345…` | Single-key account (secp256k1 pubkey verified) | 1 | — | N/A (separate protocol repo) |
| `Generator Proxy to Lion DAO CL` | `terra1zxwam5gmqvkxrj4j5s8ct92mxyd90x8snv4m7m46j685kf8d3krs4k76pq` | `187` | `a5b5ec6a61b6b7dc…` | Contract (Astroport Assembly) | — | — | N/A (separate protocol repo) |
