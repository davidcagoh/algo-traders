# Run Forward Accumulation

Use this procedure when evidence must grow beyond a historical backtest, especially
for assets without prior-cycle history. Forward accumulation is valid only if
state advances monotonically; re-fetching a capped window is not equivalent.

## Preconditions

- Define the tradable universe and remove delisted assets before accumulation.
- Freeze the strategy, lookback, rebalance, cost, and exclusion rules.
- Declare the observation floor for inferential tests and the early-kill rule.
- Separate within-regime statistical power from the cross-regime validation
  question; reaching an observation floor does not satisfy both.

## Procedure

1. Persist equity, positions, counters, and the last processed timestamp in a
   checkpoint.
2. Advance exactly one new tick from that checkpoint using the frozen rules.
3. Commit the new checkpoint and append the resulting observation to the
   evidence ledger.
4. Make CI runs restore the same input and checkpoint caches that local runs
   use. A fresh runner with missing caches is a different execution path.
5. Recompute the pre-registered early-kill and statistical-readiness checks from
   the accumulated ledger, not from a re-fetched sliding window.
6. Record failures and delistings as part of the evidence; do not silently
   replace the book.

## Stop/Failure Conditions

- A capped-history API can keep the observation count constant while dates
  slide forward.
- A stateless CI job can turn a small incremental fetch into a full historical
  backfill.
- Re-running a deterministic full-history simulation is only equivalent to a
  persistent tick when the source actually retains and grows the complete
  history.

## Output

Keep the checkpoint, append-only ledger, run configuration, and latest status in
the owning experiment. Route operational failures to Beads.

## Evidence

- [Historical forward-accumulation findings](../../archive/wiki-history/learnings-archive.md)
- [Mean-variance paper project](../../projects/freqtrade-experiment/mean-variance-paper/)
