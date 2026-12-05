import pytest
from ai_engineering_playbook.streaming import batched


def test_generator_batches():
    assert list(batched((x for x in range(7)), 3)) == [[0, 1, 2], [3, 4, 5], [6]]


def test_empty_input():
    assert list(batched([], 2)) == []


def test_invalid_batch_size():
    with pytest.raises(ValueError):
        list(batched([1], 0))
