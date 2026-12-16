
"""Limited Stock coin change algorithms.

Contains:
    - Greedy with limited coin stock.
    - Dynamic Programming with limited coin stock.
"""


def _validate_amount(amount):
    """Validate the target amount."""

    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer.")


def _validate_coins(coins):
    """Validate coin denominations."""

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
    """Validate available quantities for each coin denomination."""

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


def greedy_change_limited(amount, coins, stock):
    """
    Calculate change using Greedy with limited coin stock.

    Returns:
        (number_of_coins, used_coins)
        (None, []) if exact change is impossible.
    """

    _validate_amount(amount)
    _validate_coins(coins)
    _validate_stock(coins, stock)

    remaining = amount
    used = []

    coin_stock = sorted(zip(coins, stock), reverse=True)

    for coin, available in coin_stock:
        number = min(remaining // coin, available)

        if number:
            used.extend([coin] * number)
            remaining -= number * coin

    if remaining != 0:
        return None, []

    return len(used), used


def dp_change_limited(amount, coins, stock):
    """
    Calculate minimum change using Limited Stock Dynamic Programming.

    Each coin denomination can be used only as many times as its
    available stock.

    Returns:
        (minimum_number_of_coins, used_coins)
        (None, []) if exact change is impossible.
    """

    _validate_amount(amount)
    _validate_coins(coins)
    _validate_stock(coins, stock)

    n = len(coins)
    INF = float("inf")

    # dp[i][current]:
    # Minimum coins needed to make 'current' using the first i denominations.
    dp = [[INF] * (amount + 1) for _ in range(n + 1)]

    # choice[i][current]:
    # Number of coins of denomination i used to make 'current'.
    choice = [[-1] * (amount + 1) for _ in range(n + 1)]

    # Base case: zero coins are needed to make amount zero.
    dp[0][0] = 0

    # Process each coin denomination.
    for i in range(1, n + 1):
        coin = coins[i - 1]
        available = stock[i - 1]

        for current in range(amount + 1):

            # Never use more coins than the available stock.
            max_coins = min(available, current // coin)

            # Try using k coins of the current denomination.
            for k in range(max_coins + 1):
                previous_amount = current - k * coin

                if dp[i - 1][previous_amount] != INF:
                    candidate = dp[i - 1][previous_amount] + k

                    if candidate < dp[i][current]:
                        dp[i][current] = candidate
                        choice[i][current] = k

    # No exact solution exists with the available stock.
    if dp[n][amount] == INF:
        return None, []

    # Reconstruct the selected coins.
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



if __name__ == "__main__":
    coins = [500, 200, 100]
    amount = 600

    for stock in ([1, 3, 2], [1, 3, 0], [1, 2, 0]):
        print(f"\nCoins: {coins}  Stock: {stock}  Amount: {amount}")

        for name, func in (("Greedy", greedy_change_limited),
                           ("DP", dp_change_limited)):
            count, used = func(amount, coins, stock)

            if count is None:
                print(f"{name:<7}: Exact change only")
            else:
                print(f"{name:<7}: {count} coins {used}")
