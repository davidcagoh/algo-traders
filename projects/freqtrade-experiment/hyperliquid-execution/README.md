# Hyperliquid execution

Reusable Freqtrade scaffold for USDC-margined Hyperliquid perpetuals. It
defaults to paper mode on mainnet prices and can be switched to live trading
only through the ignored private configuration after preflight validation.

This is execution infrastructure, not a validated strategy. The included
`InfrastructureSmoke` strategy exists only to exercise the order lifecycle.

## Asset boundary

Tracked:

- Paper-safe configuration, the private-config template, and strategy interface
- Pinned runtime, Compose deployment, preflight, healthcheck, and tests
- The infrastructure-only example strategy

Ignored:

- `.env`, `.env.infra`, `config.private.json`, and wallet/API credentials
- SQLite databases, logs, backups, downloaded data, and generated reports
- VPS hostnames and deployment coordinates

## Prepare

From this directory:

```bash
./scripts/setup.sh
docker compose --env-file ops/.env -f ops/compose.yml build
docker compose --env-file ops/.env -f ops/compose.yml up -d
docker compose --env-file ops/.env -f ops/compose.yml logs -f freqtrade
```

Paper mode does not require a Hyperliquid wallet or signing key. It subscribes
to BTC/USDC and ETH/USDC perpetual candles on Hyperliquid mainnet and simulates
fills locally.

Stop the bot with:

```bash
docker compose --env-file ops/.env -f ops/compose.yml down
```

Runtime state is stored under the ignored `state/` and `logs/` directories.

## Defaults

- BTC and ETH perpetuals (`BTC/USDC:USDC`, `ETH/USDC:USDC`)
- 1x leverage, isolated margin
- Two open trades maximum
- 25 USDC maximum stake per trade
- Limit entries and exits with five-minute retry timeouts
- Market emergency exits
- Hyperliquid stop-loss-limit orders on exchange
- Paper database: `state/tradesv3.paper.sqlite`

Override the strategy with `FREQTRADE_STRATEGY` when starting Compose.

## Live switch

Use a dedicated Hyperliquid subaccount and API wallet. The API wallet can sign
trades but cannot withdraw funds. Keep the master wallet key off the bot host.

1. Stop paper mode.
2. Create `config.private.json` with `./scripts/setup.sh` if it does not exist.
3. Set `dry_run` to `false`.
4. Set `db_url` to `sqlite:////freqtrade/user_data/state/tradesv3.live.sqlite`.
5. Set `exchange.walletAddress` to the trading account or subaccount address.
6. Set `exchange.privateKey` to the API-wallet private key.
7. Run preflight:

```bash
.venv/bin/python scripts/preflight.py config.json config.private.json
```

Preflight rejects live mode when credentials are missing, the paper database
is reused, margin/trading mode is unsafe, exchange stops are disabled,
emergency exits are not market orders, or limits are exceeded.

No live order is placed by the test suite or by this scaffold's default run.

## Operator notes

- Keep one trading process per API wallet; Hyperliquid nonces are tracked per
  signer.
- Reconcile exchange fills and positions against SQLite after restarts.
- Keep the healthcheck independent from order execution.
- Test any replacement strategy and its dependencies before changing live mode.
- Never commit a private configuration or real wallet address.

## Tests

```bash
.venv/bin/python -m pytest -q tests
docker compose --env-file ops/.env -f ops/compose.yml config
```
