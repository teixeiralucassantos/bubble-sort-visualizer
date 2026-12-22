"""Bubble sort built from scratch, with every swap recorded as a
step for visualization purposes: repeatedly walks the list swapping
any adjacent out-of-order pair, with an early-exit optimization that
stops as soon as a full pass makes no swaps at all - at that point
the list is already fully sorted, and continuing would only ever
produce more no-op passes."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["SwapStep", "bubble_sort_with_steps", "replay_steps"]


@dataclass(frozen=True)
class SwapStep:
    index_a: int
    index_b: int
    snapshot_after: list

    def __post_init__(self) -> None:
        if abs(self.index_a - self.index_b) != 1:
            raise ValueError("a bubble sort step only ever swaps adjacent indices")


def bubble_sort_with_steps(values: list) -> tuple[list, list[SwapStep]]:
    """Sorts `values` (without modifying the original list) and
    returns `(sorted_values, steps)`, where `steps` records every
    swap actually performed, each carrying a full snapshot of the
    list right after that swap - enough information to replay the
    whole sort visually, one swap at a time, without needing the
    original algorithm to run again."""
    working = list(values)
    steps: list[SwapStep] = []
    n = len(working)

    for pass_end in range(n - 1, 0, -1):
        swapped_this_pass = False
        for i in range(pass_end):
            if working[i] > working[i + 1]:
                working[i], working[i + 1] = working[i + 1], working[i]
                steps.append(SwapStep(i, i + 1, list(working)))
                swapped_this_pass = True

        if not swapped_this_pass:
            # Every element from this point on is already in its
            # final sorted position - a pass with zero swaps is
            # proof the list is fully sorted, so every further pass
            # would also make zero swaps and can be skipped
            # entirely.
            break

    return working, steps


def replay_steps(original_values: list, steps: list[SwapStep]) -> list:
    """Reconstructs the final sorted list purely from the original
    values and the recorded steps, without calling the sort
    function again - used to independently confirm that the
    recorded steps genuinely describe the real sorting process,
    rather than merely looking plausible."""
    working = list(original_values)
    for step in steps:
        working[step.index_a], working[step.index_b] = working[step.index_b], working[step.index_a]
        if working != step.snapshot_after:
            raise ValueError(f"step {step} does not match replaying the recorded swaps so far")
    return working
