# bubble-sort-visualizer

Bubble sort built entirely from scratch, with every swap recorded
as a step suitable for visualization: instead of only returning
the final sorted list, it returns the full sequence of adjacent
swaps performed, each carrying a snapshot of the list right after
that swap - enough to replay the sort frame by frame.

## Decisions worth knowing

- **The early-exit optimization stops as soon as a full pass makes
  zero swaps**, rather than always running every possible pass. A
  pass with no swaps is proof the list is already fully sorted
  (nothing was out of order to move), so every further pass would
  also make zero swaps - running them anyway would only waste time
  without changing the result.
- **Each `SwapStep` carries a full snapshot of the list state right
  after that swap**, not just the two indices swapped. This trades
  a bit of memory for making visualization trivial: a UI (or this
  project's demo) can display any step's result directly, without
  needing to replay every earlier step first just to know what the
  list looked like at that point.
- **`replay_steps` independently reconstructs the sort purely from
  the recorded steps**, verifying at each step that replaying the
  swap produces exactly the recorded snapshot. This exists
  specifically to catch a scenario where the recorded steps don't
  actually describe a real sort of the given list (for example, if
  someone tried to replay the steps against the wrong original
  list) - it raises rather than silently returning a wrong result.

## Usage

```python
from bubble_sort_visualizer import bubble_sort_with_steps, replay_steps

sorted_values, steps = bubble_sort_with_steps([5, 3, 8, 1, 2])
# sorted_values == [1, 2, 3, 5, 8]
# steps[0] -> SwapStep(index_a=0, index_b=1, snapshot_after=[3, 5, 8, 1, 2])

replay_steps([5, 3, 8, 1, 2], steps) == sorted_values  # True
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: sorting a short
leaderboard of scores and walking through every recorded swap, an
already-sorted list needing zero steps, a nearly-sorted list
finishing in a single swap thanks to the early-exit optimization,
and 500 random lists all sorting correctly with consistent replays.

- `test_the_early_exit_optimization_stops_recording_once_no_swaps_occur`
  and the demo's nearly-sorted-list check specifically confirm the
  optimization is actually working, not just that the final sorted
  result happens to be correct.

## Known limitations

- This is plain bubble sort, which is O(n²) in the worst case; it
  is meant for visualizing the algorithm's behavior on small lists,
  not for sorting large datasets efficiently.
- Step snapshots store a full copy of the list at every swap, which
  is intentional for easy visualization but means memory usage
  grows with both the list size and the number of swaps performed,
  unlike an in-place sort that only tracks the current state.
