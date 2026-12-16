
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


def _validate_stock(coins, stock):
    if not isinstance(stock, (list, tuple)):
        raise ValueError("Stock must be a list or tuple.")

    if len(coins) != len(stock):
        raise ValueError("Stock length must match the number of coin denominations.")

    if any(
        isinstance(quantity, bool)
        or not isinstance(quantity, int)
        or quantity < 0
        for quantity in stock
    ):
        raise ValueError("Stock values must be non-negative integers.")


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


def dp_change_limited(amount, coins, stock):
    """
    Calculate the minimum number of coins using Limited Stock DP.

    Returns:
        (minimum_number_of_coins, used_coins)
        (None, []) if exact change is impossible.
    """

    _validate_amount(amount)
    _validate_coins(coins)
    _validate_stock(coins, stock)

    n = len(coins)
    INF = float("inf")

    dp = [[INF] * (amount + 1) for _ in range(n + 1)]
    choice = [[-1] * (amount + 1) for _ in range(n + 1)]

    dp[0][0] = 0

    for i in range(1, n + 1):
        coin = coins[i - 1]
        available = stock[i - 1]

        for current in range(amount + 1):
            max_coins = min(available, current // coin)

            for k in range(max_coins + 1):
                previous_amount = current - k * coin

                if dp[i - 1][previous_amount] != INF:
                    candidate = dp[i - 1][previous_amount] + k

                    if candidate < dp[i][current]:
                        dp[i][current] = candidate
                        choice[i][current] = k

    if dp[n][amount] == INF:
        return None, []

    used = []
    remaining = amount

    for i in range(n, 0, -1):
        k = choice[i][remaining]
        coin = coins[i - 1]

        if k > 0:
            used.extend([coin] * k)

        remaining -= k * coin

    used.sort(reverse=True)

    return dp[n][amount], used
