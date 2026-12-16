
from src.greedy import greedy_change
from src.dp import dp_change


def test_counterexample():
    coins = [1, 3, 4]
    amount = 6

    greedy_count, greedy_used = greedy_change(amount, coins)
    dp_count, dp_used = dp_change(amount, coins)

    assert greedy_count == 3
    assert dp_count == 2

    assert sum(greedy_used) == amount
    assert sum(dp_used) == amount

    assert dp_count < greedy_count
