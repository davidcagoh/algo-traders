# Source Market Data

Use this guide before adding a downloader or choosing a source for a research
question. Prefer an existing project path or a boring public API over a custom
scraper.

## Preconditions

- Name the asset class, venue, frequency, history window, and point-in-time
  requirements.
- Check whether the project already has a verified downloader.
- Check whether the data contract supports the intended experiment. Accessibility
  alone does not make a warehouse table strategy-ready.

## Procedure

Use the first source that satisfies the data contract:

1. **Subproject's existing downloader** — if a subproject already has a verified path (e.g. `projects/freqtrade-experiment/hmm-slope-experiment/research/scripts/download_hyperliquid.py`), use it. Don't reimplement.
2. **`ccxt`** — unified Python library wrapping ~100+ exchanges. Free, no auth for public endpoints. Covers OHLCV, funding rates, order book snapshots, public trades. First choice for any new exchange.
3. **Direct exchange REST API** — when ccxt's wrapper is missing a specific endpoint or imposes overhead you don't want. Binance, Bybit, OKX, Coinbase all publish documented free public APIs.
4. **Exchange S3 archives** — for bulk historical data that REST APIs cap (e.g., Hyperliquid L2 snapshots at `s3://hyperliquid-archive/market_data/`). Massive; only ingest when a specific hypothesis needs it.
5. **`yfinance`** — equities/ETFs/spot crypto, daily and hourly. Free. Use for macro covariates (SPY, DXY, VIX, gold) feeding into a crypto regime model. **Not** a perp/funding/intraday source.
6. **Scrapers (`Scrapling`, `playwright`, etc.)** — only when the data exists in a website but not in any API. Bookmark, don't default.

After selecting a source, save an immutable snapshot with a manifest and content
hash when the question needs reproducibility. Keep credentials out of manifests,
logs, and artifacts.

## Personal ClickHouse warehouse

This repository now has read-only access to David's ClickHouse warehouse through
the existing `bt data` commands. Use it as an available source when the table
matches the research question; it is not Ethan's private market-data store.
Read credentials from the root `.env`, issue metadata or bounded `SELECT`
queries, and save immutable local snapshots with manifests and content hashes.
Never put credentials in manifests or run artifacts. Operational steps are in
[David's ClickHouse guide](../../packages/backtesting-suite/docs/clickhouse.md).

The first validated path is Binance and Hyperliquid candles normalized for the
bar engine. CRSP needs explicit price, adjustment, return, and identifier
semantics. Feature tables need point-in-time availability and strict separation
of future-horizon targets. Options and prediction-market tables can be
catalogued and exported as raw snapshots, but require their own execution or
settlement models before they support backtest claims. A snapshot existing
does not by itself make a dataset valid for a strategy or backtest.

## Per-domain notes

### Crypto OHLCV

- Hyperliquid: custom downloader exists (`projects/freqtrade-experiment/hmm-slope-experiment/research/scripts/download_hyperliquid.py`); 5000-candle hard cap per (pair, timeframe). 4h ≈ 833d, 1h ≈ 208d. See `projects/freqtrade-experiment/hmm-slope-experiment/research/analysis/reports/2026-04-24-decision-002-hyperliquid-deep-history.md`.
- Binance / Bybit / OKX perps: ccxt covers all. Binance BTC perp data goes back to ~2019 — useful for *training* regime models with more cycles, **not** for *evaluating* a Hyperliquid strategy (microstructure differs).
- Coinbase / Kraken spot: ccxt covers; useful for spot vs perp basis signals.

### Funding rates

- Binance: `/fapi/v1/fundingRate` — free, no auth, paginated, years of history.
- Bybit: `/v5/market/funding/history` — same.
- Hyperliquid: covered by `projects/freqtrade-experiment/hmm-slope-experiment/research/scripts/download_hyperliquid.py --funding`; 8-hourly periods, incremental update support.
- Use case: CEX→DEX funding lead-lag (see `projects/freqtrade-experiment/hmm-slope-experiment/research/analysis/reports/learnings.md` open #6); funding-aligned HMM covariate (open #9); threshold-gated carry strategy (next experiment #2).

### Order book / microstructure

- Hyperliquid: REST `/info l2Book` for live snapshot; S3 archive for historical L2 (large, not yet ingested).
- Binance: WebSocket depth stream + REST snapshot; `python-binance` or ccxt pro for sustained capture.
- Use case: SaR slippage proxy (`projects/freqtrade-experiment/hmm-slope-experiment/research/analysis/reports/learnings.md` open #8); OFI as 1h mean-reversion signal (open #10).

### Equities / A-shares (feishu)

- Feishu competition: data is delivered by competition organisers in-band; no external sourcing needed for the IS+OOS windows.
- For independent equity research: `yfinance` (US), Tushare or AkShare (China A-share, free with rate limits).

### News / text (multimodal forecasting)

- **GDELT Project** (`archive/aurora-forecaster/aurora_forecaster/data/text_gdelt.py`):
  free, no API key, global news/event database (DOC 2.0 API). Not
  ticker-tagged — needs keyword/entity filtering per asset. Domain-matches
  TimeMMD's macro/economy-report text style, which is what
  `DecisionIntelligence/Aurora` was pretrained on — prefer this over
  asset-specific headline feeds when the goal is staying in-distribution for
  a pretrained multimodal model, not just relevance.
- **Alpha Vantage `NEWS_SENTIMENT`**
  (`archive/aurora-forecaster/aurora_forecaster/data/text_alphavantage.py`): free
  tier, API key required, directly ticker-tagged with a sentiment score.
  More relevant per-asset but a different text style (headline+summary,
  real-time) than Aurora's pretraining corpus.
- Use case: `aurora-forecaster`'s multimodal text-context leg for BTC/SPY
  (see its README) — both sources kept and compared rather than picking one
  upfront.

### Macro covariates

- `yfinance` for SPY, DXY, VIX, gold, treasuries.
- FRED API (`fredapi`) for rates, CPI, M2 — free with key.

---

## Stop/Failure Conditions

- Stop and reuse the existing downloader if one already satisfies the contract.
- Do not scrape when an API exists.
- Do not mix CEX and DEX history without recording the venue change.
- Do not treat a copied table as runnable until price, return, identifier,
  point-in-time, execution, and settlement semantics are validated.

## Output

Record the source, query or endpoint, snapshot path, manifest/hash, coverage, and
any known semantic limitations in the owning experiment.

## Evidence

- [ClickHouse guide](../../packages/backtesting-suite/docs/clickhouse.md)
- [Dataset checklist](../../projects/market-data/DATASET_CHECKLIST.md)
- [Historical sourcing notes](../../archive/wiki-history/learnings-archive.md)
