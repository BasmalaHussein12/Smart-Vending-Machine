
"""Dynamic Programming coin change algorithms."""

from src.config import DEFAULT_COINS


def _validate_amount(amount):
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer.")


def _validate_coins(coins):
    if not isinstance(coins, (list, tuple)) or not coins:
        raise ValueError("Coins must be a non-empty list or tuple.")

    if any(
        isinstance(coin, bool) or not isinstance(coin, int) or coin <= 0
        for coin in coins
    ):
        raise ValueError("Coins must be positive integers.")

    if len(set(coins)) != len(coins):
        raise ValueError("Duplicate coin denominations are not allowed.")


def build_dp_table(amount, coins):
    """
    Build the unbounded DP table.

    Returns:
        dp: Minimum number of coins for every amount.
        choice: Last coin selected for every amount.
    """

    _validate_amount(amount)
    _validate_coins(coins)

    INF = float("inf")

    dp = [INF] * (amount + 1)
    choice = [None] * (amount + 1)

    dp[0] = 0

    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current and dp[current - coin] + 1 < dp[current]:
                dp[current] = dp[current - coin] + 1
                choice[current] = coin

    return dp, choice


def dp_change(amount, coins=None):
    """
    Calculate the minimum number of coins using Unbounded DP.

    Returns:
        (minimum_number_of_coins, used_coins)
        (None, []) if exact change is impossible.
    """

    _validate_amount(amount)

    if coins is None:
        coins = DEFAULT_COINS

    dp, choice = build_dp_table(amount, coins)

    if dp[amount] == float("inf"):
        return None, []

    used = []
    remaining = amount

    while remaining > 0:
        coin = choice[remaining]
        used.append(coin)
        remaining -= coin

    used.sort(reverse=True)

    return dp[amount], used
