import random

import pytest

from bubble_sort_visualizer import SwapStep, bubble_sort_with_steps, replay_steps


class TestSwapStepValidation:
    def test_a_non_adjacent_swap_is_rejected(self):
        with pytest.raises(ValueError):
            SwapStep(0, 2, [1, 2, 3])


class TestBubbleSortWithSteps:
    def test_sorts_a_typical_unsorted_list(self):
        sorted_values, _ = bubble_sort_with_steps([5, 3, 8, 1, 2])
        assert sorted_values == [1, 2, 3, 5, 8]

    def test_an_already_sorted_list_records_no_swaps(self):
        sorted_values, steps = bubble_sort_with_steps([1, 2, 3])
        assert sorted_values == [1, 2, 3]
        assert steps == []

    def test_an_empty_list_sorts_to_itself_with_no_steps(self):
        sorted_values, steps = bubble_sort_with_steps([])
        assert sorted_values == []
        assert steps == []

    def test_the_original_list_passed_in_is_not_modified(self):
        original = [3, 1, 2]
        bubble_sort_with_steps(original)
        assert original == [3, 1, 2]

    def test_every_recorded_step_is_an_adjacent_swap(self):
        _, steps = bubble_sort_with_steps([4, 3, 2, 1])
        for step in steps:
            assert abs(step.index_a - step.index_b) == 1

    def test_a_fully_reverse_sorted_list_still_sorts_correctly(self):
        sorted_values, _ = bubble_sort_with_steps([5, 4, 3, 2, 1])
        assert sorted_values == [1, 2, 3, 4, 5]

    def test_the_early_exit_optimization_stops_recording_once_no_swaps_occur(self):
        """A list that is already sorted except that a single pass
        is still needed should not keep recording further no-op
        passes once a full pass makes zero swaps - the early-exit
        optimization this relies on."""
        # [1, 2, 3, 4, 6, 5] needs exactly one swap (6, 5) to finish.
        _, steps = bubble_sort_with_steps([1, 2, 3, 4, 6, 5])
        assert len(steps) == 1


class TestReplaySteps:
    def test_replaying_the_recorded_steps_reproduces_the_sorted_result(self):
        original = [5, 3, 8, 1, 2]
        sorted_values, steps = bubble_sort_with_steps(original)
        assert replay_steps(original, steps) == sorted_values

    def test_replaying_against_a_different_starting_list_detects_the_mismatch(self):
        """Replay is meant to independently verify that recorded
        steps really describe the actual sort - if the steps don't
        match the list they're replayed against, that must be
        caught rather than silently producing a wrong result."""
        _, steps = bubble_sort_with_steps([5, 3, 8, 1, 2])
        with pytest.raises(ValueError):
            replay_steps([9, 9, 9, 9, 9], steps)


class TestRandomStressConsistency:
    def test_many_random_lists_sort_correctly_and_replay_consistently(self):
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 20) for _ in range(n)]
            sorted_values, steps = bubble_sort_with_steps(values)
            assert sorted_values == sorted(values)
            assert replay_steps(values, steps) == sorted_values
