
from src.limited_stock import dp_change_limited
from src.limited_stock import greedy_change_limited


def test_limited_stock_normal_case():
    assert dp_change_limited(
        150, [25, 50, 100], [2, 1, 1]
    ) == (2, [100, 50])


def test_limited_stock_impossible():
    assert dp_change_limited(
        75, [50, 100], [1, 1]
    ) == (None, [])


def test_limited_stock_empty():
    assert dp_change_limited(
        50, [50, 100], [0, 0]
    ) == (None, [])


def test_limited_stock_limit_respected():
    assert dp_change_limited(
        200, [100], [1]
    ) == (None, [])


def test_limited_stock_zero_amount():
    assert dp_change_limited(
        0, [25, 50], [2, 2]
    ) == (0, [])


def test_limited_stock_invalid_stock_length():
    try:
        dp_change_limited(100, [25, 50], [1])
        assert False
    except ValueError:
        pass


def test_limited_stock_negative_stock():
    try:
        dp_change_limited(100, [25, 50], [1, -1])
        assert False
    except ValueError:
        pass


def test_greedy_and_dp_same_stock():
    coins = [25, 50, 100]
    stock = [2, 1, 1]
    amount = 150

    greedy_result = greedy_change_limited(amount, coins, stock)
    dp_result = dp_change_limited(amount, coins, stock)

    assert greedy_result[1] == dp_result[1]
    assert greedy_result[0] == dp_result[0]
