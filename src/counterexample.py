
"""Demonstrate a counterexample where Greedy is not optimal."""

from src.greedy import greedy_change
from src.dp import dp_change


def demonstrate_counterexample():
    coins = [1, 3, 4]
    amount = 6

    greedy_count, greedy_solution = greedy_change(amount, coins)
    dp_count, dp_solution = dp_change(amount, coins)

    print("=== Coin Change Counterexample ===")
    print(f"Coins set : {coins}")
    print(f"Target    : {amount}")
    print()

    print(f"Greedy result : {greedy_solution} -> {greedy_count} coins")
    print(f"DP result     : {dp_solution} -> {dp_count} coins")
    print()

    print("Why Greedy fails:")
    print(
        "Greedy selects 4 first, leaving 2. "
        "It then needs two 1-value coins."
    )
    print("Greedy solution: [4, 1, 1] -> 3 coins")

    print("\nWhy DP succeeds:")
    print(
        "DP finds that two 3-value coins form the target amount."
    )
    print("Optimal solution: [3, 3] -> 2 coins")

    assert greedy_count == 3
    assert dp_count == 2
    assert sum(greedy_solution) == amount
    assert sum(dp_solution) == amount

    print("\nCounterexample verified successfully!")


if __name__ == "__main__":
    demonstrate_counterexample()
