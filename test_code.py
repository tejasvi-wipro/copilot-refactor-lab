import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([], []),
        ([3, 1, 2], [1, 2, 3]),
        ([1, 1, 1], [1, 1, 1]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_accepts_tuple():
    assert bubble_sort((3, 1, 2)) == [1, 2, 3]


def test_bubble_sort_does_not_modify_original_list():
    values = [3, 1, 2]

    bubble_sort(values)

    assert values == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([-2, -3], 13),
        ((2, 4), 20),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
