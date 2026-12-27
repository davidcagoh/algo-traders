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

## 2026-12-27 — Scheduled scan blocked by DNS

Keep 2026-08-05 as the last reconciled baseline. The priority window was
2026-12-07 through 2026-12-27 inclusive. The intervening delta remains open.
All local manifest links resolved and all source files were accounted for.
Both `bd prime` and `bd ready` failed because `bd` was unavailable. The
passive issue export provided context only. Live issue status is unknown.

Each query below was attempted separately on arXiv (all fields), SSRN
(keywords), Crossref (query with the publication dates above), Google Scholar
and SpringerLink. All 150 attempts failed before HTTP (curl 6, host resolution).
The network approval request failed. No thread returned metadata to screen,
so zero selections provide no evidence about publication volume. No PDF
retrieval or draft was applicable. No adaptive terms were proposed because
improved retrieval of relevant, unique papers could not be assessed.

### crypto_funding_perps

- `cryptocurrency perpetual futures funding rate`
- `crypto carry basis cross-exchange`
- `perpetual DEX market making`
- `open interest liquidation cascade`
- `Hyperliquid liquidity slippage`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.

### crypto_regimes_trend_reversion

- `cryptocurrency regime detection hidden Markov causal`
- `crypto trend following out-of-sample`
- `crypto mean reversion intraday 1h 4h`
- `regime label stability duration dependence`
- `cross-asset parameter transfer cryptocurrency`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.

### crypto_microstructure_execution

- `cryptocurrency order flow imbalance execution costs`
- `perpetual futures market microstructure maker taker`
- `crypto slippage market impact latency queue position`
- `crypto flash crash liquidity stress`
- `on-chain flow intraday return forecasting`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.

### strategy_evaluation_validation

- `trading strategy purged walk-forward double out-of-sample`
- `backtest overfitting multiple testing deflated Sharpe PBO`
- `dependent bootstrap Sharpe HAC trading panel`
- `model confidence set strategy selection`
- `backtest live performance decay regime benchmark`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.

### strategy_evaluation_execution_risk

- `transaction cost aware trading strategy evaluation`
- `slippage capacity turnover market impact backtest`
- `paper trading live trading reconciliation`
- `evidence audit reproducible quantitative trading`
- `funding cost perpetual futures backtest`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.

### quant_research_agents

- `LLM quantitative research agent evaluation`
- `automated alpha research audit provenance`
- `agentic backtesting benchmark temporal leakage`
- `hypothesis generation trading multiple testing`
- `conversational history strategy ideation bias`

25 DNS failures. Screened 0, rejected 0, selected 0. No PDFs or keyword changes.
