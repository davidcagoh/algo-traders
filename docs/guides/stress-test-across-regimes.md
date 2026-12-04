# Stress-Test a Strategy Across Regimes

Use this procedure when a held-out result comes from one market regime and the
strategy's claimed mechanism depends on surviving a different one. It tests the
mechanism, not a newly tuned parameter set.

## Preconditions

- Freeze the strategy code and parameters before selecting the stress window.
- Define the regime characteristics the window must contain, not only its
  calendar dates.
- Select the primary venue and an optional secondary venue before seeing
  results. Do not search across venues after a near miss.
- Pre-register pass, fail, and ambiguous outcomes.

## Procedure

1. Run the unchanged strategy on a venue and window containing the regime that
   matters to the claim.
2. Compare against the relevant counterfactual. For a hedge, compare hedged and
   unhedged results using the same universe and dates.
3. Evaluate return, drawdown, risk-adjusted performance, turnover, and tail
   shape separately. A lower maximum drawdown does not prove lower tail risk.
4. Apply the pre-registered criteria exactly. If the primary result is
   ambiguous, run the pre-declared secondary venue; otherwise stop.
5. Record the result as binding or falsifying evidence in the owning experiment.

## Stop Conditions

- Do not re-tune after seeing the stress result.
- Do not treat a monotone bull or bear window as evidence of cross-regime
  robustness.
- Do not generalize the mechanism from one venue without testing whether its
  selection rule still ranks assets sensibly there.
- Do not turn a failed stress test into a search for another venue that passes.

## Output

Record the frozen configuration, regime rationale, selected venues, pass/fail
criteria, results, and decision. Link to the dated evidence rather than copying
it into the guide.

## Evidence

- [Cross-cycle decision](../../archive/equity-trend-vol/decisions/006-cross-cycle-stress-test.md)
- [HSI binding result](../../archive/equity-trend-vol/results/2026-05-20-cross-cycle-hsi-BINDING.md)
- [Historical cross-project findings](../../archive/wiki-history/learnings-archive.md)
