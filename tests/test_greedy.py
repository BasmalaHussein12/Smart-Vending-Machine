
from src.greedy import greedy_change
from src.limited_stock import greedy_change_limited

def test_greedy():
    tests = [
        (0, 0),
        (25, 1),
        (50, 1),
        (175, 3),
        (600, 2),
        (2500, 2),
        (3075, 4),
        (6000, 3),
        (10, None),
        (30, None),
        (110, None),
    ]

    for amount, expected in tests:
        count, used = greedy_change(amount)

        assert count == expected
        assert count is None or sum(used) == amount

    count, used = greedy_change(6, [1, 3, 4])
    assert count == 3
    assert used == [4, 1, 1]


def test_greedy_negative_amount():
    try:
        greedy_change(-5)
        assert False
    except ValueError:
        pass


def test_greedy_invalid_coin():
    try:
        greedy_change(100, [0, 50])
        assert False
    except ValueError:
        pass


def test_greedy_limited_stock():
    assert greedy_change_limited(
        150, [25, 50, 100], [2, 1, 1]
    ) == (2, [100, 50])

    assert greedy_change_limited(
        75, [50, 100], [1, 1]
    ) == (None, [])

    assert greedy_change_limited(
        50, [50, 100], [0, 0]
    ) == (None, [])


def test_greedy_duplicate_coins_rejected():
    try:
        greedy_change(100, [50, 50])
        assert False
    except ValueError:
        pass


def test_greedy_invalid_stock():
    try:
        greedy_change_limited(100, [50], [-1])
        assert False
    except ValueError:
        pass
