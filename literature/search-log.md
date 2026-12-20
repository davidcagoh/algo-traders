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

## 2026-12-20 — Scheduled scan blocked before retrieval

Last reconciled on 2026-08-05. All 27 PDFs and all crypto source notes
were indexed, and all local manifest links resolved. The bd CLI was missing
for both prime and ready. Open issue context came from the passive JSONL
export and may be stale.

Each query below was attempted separately on arXiv, SSRN, Crossref,
Google Scholar and ScienceDirect. The intended 21-day publication window
was 2026-11-30 through 2026-12-20 UTC inclusive. DNS resolution failed
before any response and the network approval request failed. These attempts
leave coverage since August 5 unverified. Retain that date for delta recovery.

No adaptive terms were active. No additions met the evidence and retrieval
requirements. Seed terms remain unchanged.

### crypto_funding_perps

- `cryptocurrency perpetual futures funding rate`
- `crypto carry basis cross-exchange`
- `perpetual DEX market making`
- `open interest liquidation cascade`
- `Hyperliquid liquidity slippage`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.

### crypto_regimes_trend_reversion

- `cryptocurrency regime detection hidden Markov causal`
- `crypto trend following out-of-sample`
- `crypto mean reversion intraday 1h 4h`
- `regime label stability duration dependence`
- `cross-asset parameter transfer cryptocurrency`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.

### crypto_microstructure_execution

- `cryptocurrency order flow imbalance execution costs`
- `perpetual futures market microstructure maker taker`
- `crypto slippage market impact latency queue position`
- `crypto flash crash liquidity stress`
- `on-chain flow intraday return forecasting`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.

### strategy_evaluation_validation

- `trading strategy purged walk-forward double out-of-sample`
- `backtest overfitting multiple testing deflated Sharpe PBO`
- `dependent bootstrap Sharpe HAC trading panel`
- `model confidence set strategy selection`
- `backtest live performance decay regime benchmark`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.

### strategy_evaluation_execution_risk

- `transaction cost aware trading strategy evaluation`
- `slippage capacity turnover market impact backtest`
- `paper trading live trading reconciliation`
- `evidence audit reproducible quantitative trading`
- `funding cost perpetual futures backtest`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.

### quant_research_agents

- `LLM quantitative research agent evaluation`
- `automated alpha research audit provenance`
- `agentic backtesting benchmark temporal leakage`
- `hypothesis generation trading multiple testing`
- `conversational history strategy ideation bias`

All 25 requests failed at DNS. Screened 0, selected 0, rejected 0.
No metadata available for review, no PDF attempted, no keyword changes.
