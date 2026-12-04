# Project Documentation

Procedural knowledge for this repository. Active tasks, open questions, and
handoffs live in Beads; this directory records how to do work that outlives a
single issue.

## Guides

| If you need to... | Read |
|---|---|
| Find or prepare market data | [Source market data](guides/source-market-data.md) |
| Run a target-weight backtest | [Run the backtesting suite](guides/run-backtesting-suite.md) |
| Explore shared series before writing a strategy | [Explore market data](guides/explore-market-data.md) |
| Query or snapshot the read-only warehouse | [ClickHouse workflow](../packages/backtesting-suite/docs/clickhouse.md) |
| Define stop rules before testing a strategy | [Pre-register strategy kill criteria](guides/pre-register-strategy-kill-criteria.md) |
| Test whether a strategy survives a different market regime | [Stress-test across regimes](guides/stress-test-across-regimes.md) |
| Accumulate forward evidence from a capped-history API | [Run forward accumulation](guides/run-forward-accumulation.md) |
| Validate a strategy against multiple testing | [Validate strategy results](../packages/evaluation-framework/docs/validate-strategy-results.md) |
| Decide whether a candidate improves the portfolio | [Evaluate portfolio diversification](../packages/evaluation-framework/docs/evaluate-portfolio-diversification.md) |
| Deploy or monitor the paper execution path | [Live operations](../projects/freqtrade-experiment/hmm-slope-experiment/execution/LIVE_OPERATIONS.md) |
| Run the reusable Hyperliquid paper/live scaffold | [Hyperliquid execution](../projects/freqtrade-experiment/hyperliquid-execution/README.md) |

## Reference

- [Strategy archetypes](reference/strategy-archetypes.md)
- [Divergence portfolio theory](reference/divergence-portfolio-theory.md)
- [Multi-objective search design](reference/multi-objective-search-design.md)
- [Random-projection stability](reference/random-projection-stability.md)

## Ownership Rules

- Put cross-project procedures in `docs/guides/`.
- Put code-specific procedures beside the code they operate.
- Keep theory, catalogs, and unexecuted designs in `docs/reference/`.
- Keep dated experiment evidence with the experiment, or in `archive/` after
  the experiment is retired.
- Put mutable work in Beads, not in documentation.

## History

- Retired wiki state: [`archive/wiki-history/`](../archive/wiki-history/)
- Archived SGX/IDX/HSI evidence:
  [`archive/equity-trend-vol/`](../archive/equity-trend-vol/)
