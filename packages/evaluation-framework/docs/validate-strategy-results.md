# Validate Strategy Results

Use this guide once a search tests more than one configuration, or whenever an
LLM iterates on strategy parameters. The procedure combines honest
out-of-sample evaluation, multiple-testing deflation, and a final sealed holdout.

## Preconditions

- Define the full candidate set and the true search size before scoring.
- Define the held-out window and its required regime coverage.
- Pre-register the DSR, PBO, Pareto, and held-out gates.
- Keep the ledger append-only and include discarded trials.

## Procedure

1. Use walk-forward CV as the minimum split and purged/combinatorial CV at sweep
   scale.
2. Require each fold to contain enough trades and the regimes the strategy is
   meant to survive.
3. Compute DSR using the true trial count and a representative cross-trial
   Sharpe variance.
4. Compute PBO as an independent consistency check.
5. Apply only the pre-registered gate to the leaderboard.
6. Run the surviving configuration once on the sealed holdout.

## Why this matters

If you try N strategy configurations and pick the winner by max-Sharpe, the expected max Sharpe under the null (no real edge) grows with √log(N). At N=100 random configs on 32 trades, you can expect a "winner" with Sharpe ~1.5 that has zero true edge. This is the structural source of the backtest-to-live deterioration documented in [Liu 2026](../../../literature/crypto-markets/2604.18821-backtest-regime-live-performance.md).

The fix is two-part: **proper cross-validation** (so each tested config gets honest OOS scores) + **deflation** (so the act of testing many configs is accounted for in the final claim).

---

## Cross-validation

### Walk-forward (minimum bar)

- Split chronologically: train on [t0, t1], test on (t1, t2], train on [t0, t2], test on (t2, t3], etc.
- Always preserves time order. Required for any strategy with state or autocorrelated residuals.
- Insufficient at sweep scale because adjacent fold boundaries leak information through autocorrelated returns.

### Combinatorial Purged CV (CPCV) — preferred at sweep scale

López de Prado, *Advances in Financial Machine Learning*, ch. 7.

- Partition the timeline into K disjoint groups.
- Train on K−k groups, test on the k held-out groups; repeat across all combinations.
- **Purge** training samples whose labels overlap test windows (matters for any holding period > 1 bar).
- **Embargo** a buffer (typically 1–5% of total data, or ≥ max holding period) between train and test to kill autocorrelation leakage.
- Yields multiple held-out paths, not just one — variance across paths is itself a signal (the `OOS-stability` objective in `multi-objective-search.md`).

### Fold-level requirements

- Each fold must cover at least one bull and one bear sub-window — otherwise you optimise for regime presence, not strategy skill.
- Each fold must contain enough trades for the metric to be statistically meaningful (≥30–50 closed trades minimum for Calmar; SQN works at lower N).
- Report per-fold metrics, not just the mean. A strategy with mean Calmar 5 and per-fold variance 4 is worse than one with mean 4 and variance 0.5.

---

## Deflation

### Deflated Sharpe Ratio (DSR)

Bailey & López de Prado 2014.

- Adjusts observed Sharpe for the number of trials, skewness, and kurtosis of returns.
- Inputs: observed SR, N (trials), variance of trial SRs, return skew/kurtosis, sample length.
- Output: probability that true SR > 0 given the trial structure.
- Use as the primary gate: a config that doesn't clear DSR > some threshold (often 0.95) does not graduate.

### Probability of Backtest Overfitting (PBO)

Bailey, Borwein, López de Prado, Zhu 2014.

- Combinatorial procedure: split data into N pairs of (in-sample, out-of-sample), compute fraction of trials where the IS-best config performs below median OOS.
- PBO < 0.5 means the in-sample winner is more often than not actually skilled OOS.
- Complements DSR: DSR adjusts a single metric for trial count; PBO measures the *consistency* of IS-OOS rank.

### Held-out window

- Beyond CPCV folds, hold out a final window untouched during all search and tuning.
- Run the gate-passing config on it once, at the end, no further tuning.
- This is the only number you should trust when deciding whether to paper-trade live.
- As of 2026-08-06 this is mechanically enforced, not just a rule to remember: `packages/evaluation-framework/evaluation/holdout.py`'s `seal_holdout`/`guard`/`break_seal` make a partial peek raise `HoldoutViolation` and log an irreversible break with a reason, rather than relying on discipline. `packages/evaluation-framework/evaluation/splits.py` provides `PurgedKFold`, `PurgedWalkForward`, `DoubleOOSSplit`, and `combinatorial_purged_splits` (CPCV) with purge+embargo built in.

---

## Pre-registration

**Write the gate before running the sweep**, not after. Suggested template:

```
Sweep: <name>
Search space: <primitive grammar, N total configs>
CV: CPCV with K=<K>, embargo=<%>
Pareto objectives: <list>
Gate (must pass ALL):
  - DSR > <threshold>
  - PBO < <threshold>
  - Pareto-non-dominated on ≥<n> of <total> objectives
  - Held-out window: positive Calmar AND positive Sharpe
Held-out window: <date range, untouched>
```

Commit this to the repo before the first run. After the run, only configs that clear the pre-registered gate get a leaderboard row.

**Correction (2026-08-06):** pre-registration is not a substitute for DSR/PBO as a gate — it removes researcher degrees of freedom (silently moved thresholds, post-hoc criteria) but does not correct for cross-trial dependence, non-normality, or the sampling distribution of the selected maximum. Those require DSR/PBO/SPA on their own terms. See the [historical decision archive](../../../archive/wiki-history/decisions-archive.md) and `evaluation/dsr.py`.

---

## Stop/Failure Conditions

- **Reporting the best of N without disclosing N.** Sharpe of 2.5 from a sweep of 1000 configs is not the same as Sharpe 2.5 from a single hypothesis-driven backtest. The leaderboard should record both the metric and the search size.
- **Iterating on the held-out window.** Once you peek, it's no longer held out. Burn it and use a new one.
- **CV without purge or embargo.** Adjacent folds will leak; you'll get inflated OOS scores that collapse live.
- **Single-fold "OOS" as a deflation substitute.** One held-out window passes by chance ~50% of the time for a noise strategy. CPCV gives you the variance across paths, which is the actual signal.

## Output

Record the search-space size, split design, per-fold metrics, DSR/PBO inputs,
pre-registered gate, and one-shot holdout result.

## Evidence

- [Evaluation framework tests](../tests/)
- [Evaluation framework API and module map](../evaluation/README.md)
