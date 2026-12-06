# Literature Search Log

Append one dated section per scheduled or manual scan. Record every configured
thread, queries used, candidates screened, selections, access failures, and any
keyword proposal. A no-result scan is useful evidence and must still be logged.

Seed terms in [`search-config.yml`](search-config.yml) are immutable to the
scheduled agent. Candidate terms may be added only under that file's keyword
policy and must include evidence here; only a human-reviewed change may retire a
term.

## 2026-08-05 — Corpus reconciliation

- Reconciled existing crypto-market source notes and strategy-evaluation papers.
- Added validated PDFs where legally retrievable and explicit records where
  SSRN, MDPI, Preprints.org, or publisher retrieval failed.
- Established six recurring search threads and bounded keyword-refinement rules.

## 2026-12-06 — Scheduled scan blocked by source access

- Previous corpus baseline: 2026-08-05. Reconciled all local PDFs and crypto source notes against the root and collection manifests. Every source file had an index link, and every local document link resolved.
- Applied the configured 21-day priority window (2026-11-15 through 2026-12-06). The older delta since 2026-08-05 remains unsearched. This entry records an attempt and does not advance the last successful search date.
- `bd prime` and `bd ready` could not run because `bd` was unavailable. The passive issue export yielded no matching open issue titles and could not establish current Beads state.
- Each literal query below was submitted to Crossref (`query.bibliographic`, publication dates 2026-11-15 through 2026-12-06, 10 rows), arXiv (`all:(QUERY) AND submittedDate:[202611150000 TO 202612062359]`, max 10), SSRN (`term`), Google Scholar (`q`, `as_ylo=2026`), and publisher discovery via Google (`QUERY (site:sciencedirect.com OR site:springer.com OR site:wiley.com OR site:academic.oup.com) after:2026-11-14 before:2026-12-07`). SSRN and Scholar recency would have required screening returned dates.
- All 150 requests failed before HTTP with curl exit 6 (DNS resolution failure). The runner rejected the escalated network retry with `approval request failed`. Publisher discovery stopped before individual publisher pages could be identified.
- Selection limits were two per thread and eight overall. No adaptive terms were configured. No proposed term had two verified relevant sources or support from a verified relevant Beads issue, so the keyword policy yielded zero additions.

### `crypto_funding_perps`

Exact seed queries

- `cryptocurrency perpetual futures funding rate`
- `crypto carry basis cross-exchange`
- `perpetual DEX market making`
- `open interest liquidation cascade`
- `Hyperliquid liquidity slippage`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.

### `crypto_regimes_trend_reversion`

Exact seed queries

- `cryptocurrency regime detection hidden Markov causal`
- `crypto trend following out-of-sample`
- `crypto mean reversion intraday 1h 4h`
- `regime label stability duration dependence`
- `cross-asset parameter transfer cryptocurrency`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.

### `crypto_microstructure_execution`

Exact seed queries

- `cryptocurrency order flow imbalance execution costs`
- `perpetual futures market microstructure maker taker`
- `crypto slippage market impact latency queue position`
- `crypto flash crash liquidity stress`
- `on-chain flow intraday return forecasting`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.

### `strategy_evaluation_validation`

Exact seed queries

- `trading strategy purged walk-forward double out-of-sample`
- `backtest overfitting multiple testing deflated Sharpe PBO`
- `dependent bootstrap Sharpe HAC trading panel`
- `model confidence set strategy selection`
- `backtest live performance decay regime benchmark`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.

### `strategy_evaluation_execution_risk`

Exact seed queries

- `transaction cost aware trading strategy evaluation`
- `slippage capacity turnover market impact backtest`
- `paper trading live trading reconciliation`
- `evidence audit reproducible quantitative trading`
- `funding cost perpetual futures backtest`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.

### `quant_research_agents`

Exact seed queries

- `LLM quantitative research agent evaluation`
- `automated alpha research audit provenance`
- `agentic backtesting benchmark temporal leakage`
- `hypothesis generation trading multiple testing`
- `conversational history strategy ideation bias`

Outcome: 25 attempts failed at DNS. Zero candidates screened, rejected, or selected because no records were returned. No PDF retrievals, access records, or keyword changes.
