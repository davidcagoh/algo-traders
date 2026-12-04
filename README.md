# Algo Traders

Algorithmic-trading research workspace with one completed crypto experiment,
shared evaluation tooling, procedural documentation, literature, and
active writing projects.

## Current experiment

[`projects/freqtrade-experiment/`](projects/freqtrade-experiment/) contains two sibling projects:
the original HMM/slope lifecycle and a collaborator-owned mean-variance track.

The `HmmSmaSlopeV2` paper run is stopped and parked. The original 30-day gate
was incomplete with two closed trades. The full extended run closed 21 trades
for -35.40 USDC (-3.54%), with a 4.8% win rate and an 11-loss streak. See the
[canonical experiment record](projects/freqtrade-experiment/hmm-slope-experiment/EXPERIMENT.md).

Key paths:

- [Research](projects/freqtrade-experiment/hmm-slope-experiment/research/) — strategies, configs, data, backtests, and reports.
- [Execution records](projects/freqtrade-experiment/hmm-slope-experiment/execution/records/) — binding gate, checkpoints, final evaluation, and shutdown.
- [Monitoring](projects/freqtrade-experiment/hmm-slope-experiment/monitoring/) — read-only SQLite → Supabase → Vercel tape.
- [Mean-variance paper project](projects/freqtrade-experiment/mean-variance-paper/) — collaborator-owned signed-MV paper monitor, separate from live monitoring.
- [Hyperliquid execution](projects/freqtrade-experiment/hyperliquid-execution/) — paper-first Freqtrade scaffold with a guarded live configuration.

## Archived forecasting experiment

[`archive/aurora-forecaster/`](archive/aurora-forecaster/) — forecasting archetype using
[DecisionIntelligence/Aurora](https://huggingface.co/DecisionIntelligence/Aurora),
a pretrained multimodal generative forecaster. Archived for reference; see its
README and [`archive/wiki-history/`](archive/wiki-history/) for recorded results
and open research questions.

## Shared material

- [Backtesting guide](docs/guides/run-backtesting-suite.md) — beginner-friendly steps from a strategy class to reports and cost sweeps.
- [EDA guide](docs/guides/explore-market-data.md) — beginner-friendly steps for finding, plotting, correlating, and regressing time series.
- [Documentation](docs/README.md) — cross-project guides, owned procedures, and reference material.
- [Market dataset](projects/market-data/DATASET_CHECKLIST.md) — shared crypto, derivatives, macro, market, on-chain, DeFi, and sentiment store with coverage checklist.
- [Time-series lab](packages/timeseries-lab/) — searchable notebook API for loading, transforming, plotting, correlating, and regressing any stored series.
- [Backtesting suite](packages/backtesting-suite/) — platform-agnostic target-weight simulation with independently configured execution and transaction costs.
- [Evaluation framework](packages/evaluation-framework/) — reusable metrics package, manuscript, essay, and worked example in one ongoing project.
- [Literature](literature/) — indexed PDFs, paper notes, surveys, and per-thread search history.
- [Quant research agent](projects/quant-research-agent/) — reusable research-loop pattern and search automation specification.

## Layout

```text
algo-traders/
├── packages/              # reusable installable libraries
│   ├── backtesting-suite/
│   ├── evaluation-framework/
│   ├── research-strategies/
│   └── timeseries-lab/
├── projects/              # runnable research and workflows
│   ├── forecast-evaluation/
│   ├── freqtrade-experiment/
│   ├── market-data/
│   └── quant-research-agent/
├── docs/                  # guides, notebooks, and reference material
├── literature/            # PDFs and paper notes
├── archive/               # archived projects and dated evidence
├── data/                  # local generated market data
└── backtest-artifacts/    # local generated backtest output
```

The archived SGX/IDX/HSI `trend_vol` records remain under
[`archive/equity-trend-vol/`](archive/equity-trend-vol/); their
implementation is not part of this repository.
