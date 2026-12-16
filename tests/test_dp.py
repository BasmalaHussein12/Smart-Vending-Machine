
from src.dp import dp_change
from src.limited_stock import dp_change_limited


def test_dp():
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
        count, used = dp_change(amount)

        assert count == expected
        assert count is None or sum(used) == amount


def test_dp_counterexample():
    count, used = dp_change(6, [1, 3, 4])

    assert count == 2
    assert used == [3, 3]
    assert sum(used) == 6


def test_dp_negative_amount():
    try:
        dp_change(-5)
        assert False
    except ValueError:
        pass


def test_dp_invalid_coin():
    try:
        dp_change(100, [0, 50])
        assert False
    except ValueError:
        pass


def test_dp_duplicate_coins_rejected():
    try:
        dp_change(100, [50, 50])
        assert False
    except ValueError:
        pass
