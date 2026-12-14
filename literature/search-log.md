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

## 2026-12-14 — Blocked scheduled scan

Keep 2026-08-05 as the last completed baseline. The 21-day priority window
was November 24 through December 14 inclusive. The full delta since August 5
remains open. Local index links resolved and all local PDF filenames appeared
in the manifests. Both `bd prime` and `bd ready` failed because `bd` was
unavailable. The issue export provided historical context only.

Each query below was sent separately to all five endpoints with the query
URL-encoded using quote_plus in place of Q.

- `https://export.arxiv.org/api/query?search_query=all:Q`
- `https://papers.ssrn.com/sol3/results.cfm?txtKey_Words=Q`
- `https://api.crossref.org/works?filter=from-pub-date:2026-11-24,until-pub-date:2026-12-14&query=Q`
- `https://scholar.google.com/scholar?q=Q`
- `https://link.springer.com/search?query=Q`

All 150 requests failed before HTTP with temporary name resolution errors
(errno -3). Network escalation failed. Candidate availability is unknown.
Across all threads there were no candidate rejections or PDF attempts.
No adaptive terms proposed. No new source evidence or verified live issue
established a retrieval improvement. Seeds remain unchanged.

### `crypto_funding_perps`

- `cryptocurrency perpetual futures funding rate`
- `crypto carry basis cross-exchange`
- `perpetual DEX market making`
- `open interest liquidation cascade`
- `Hyperliquid liquidity slippage`

25 DNS failures. Zero candidates screened and zero sources selected.

### `crypto_regimes_trend_reversion`

- `cryptocurrency regime detection hidden Markov causal`
- `crypto trend following out-of-sample`
- `crypto mean reversion intraday 1h 4h`
- `regime label stability duration dependence`
- `cross-asset parameter transfer cryptocurrency`

25 DNS failures. Zero candidates screened and zero sources selected.

### `crypto_microstructure_execution`

- `cryptocurrency order flow imbalance execution costs`
- `perpetual futures market microstructure maker taker`
- `crypto slippage market impact latency queue position`
- `crypto flash crash liquidity stress`
- `on-chain flow intraday return forecasting`

25 DNS failures. Zero candidates screened and zero sources selected.

### `strategy_evaluation_validation`

- `trading strategy purged walk-forward double out-of-sample`
- `backtest overfitting multiple testing deflated Sharpe PBO`
- `dependent bootstrap Sharpe HAC trading panel`
- `model confidence set strategy selection`
- `backtest live performance decay regime benchmark`

25 DNS failures. Zero candidates screened and zero sources selected.

### `strategy_evaluation_execution_risk`

- `transaction cost aware trading strategy evaluation`
- `slippage capacity turnover market impact backtest`
- `paper trading live trading reconciliation`
- `evidence audit reproducible quantitative trading`
- `funding cost perpetual futures backtest`

25 DNS failures. Zero candidates screened and zero sources selected.

### `quant_research_agents`

- `LLM quantitative research agent evaluation`
- `automated alpha research audit provenance`
- `agentic backtesting benchmark temporal leakage`
- `hypothesis generation trading multiple testing`
- `conversational history strategy ideation bias`

25 DNS failures. Zero candidates screened and zero sources selected.
