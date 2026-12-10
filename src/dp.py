
DEFAULT_COINS = [25, 50, 100, 500, 1000, 2000]


def dp_change(amount, coins=None):
    """
    Return (minimum_number_of_coins, list_of_coins).
    Return (None, []) if exact change is impossible.
    """

    if coins is None:
        coins = DEFAULT_COINS

    # ---- Input validation ----
    if not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer")

    if not coins or any(
        not isinstance(c, int) or c <= 0 for c in coins
    ):
        raise ValueError("Coins must be a non-empty list of positive integers")

    # ---- Initialize DP table ----
    INF = float("inf")

    dp = [INF] * (amount + 1)
    choice = [None] * (amount + 1)

    dp[0] = 0

    # ---- Fill DP table ----
    for current in range(1, amount + 1):

        for coin in coins:

            if coin <= current:

                if dp[current - coin] + 1 < dp[current]:

                    dp[current] = dp[current - coin] + 1
                    choice[current] = coin

    # ---- Check if change is possible ----
    if dp[amount] == INF:
        return None, []

    # ---- Reconstruct optimal solution ----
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
    Return the minimum number of coins using limited stock.
    Return (None, []) if exact change is impossible.
    """

    # ---- Input validation ----
    if not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer")

    if not coins or any(
        not isinstance(c, int) or c <= 0 for c in coins
    ):
        raise ValueError("Coins must be a non-empty list of positive integers")

    if (
        not isinstance(stock, (list, tuple))
        or len(coins) != len(stock)
        or any(not isinstance(s, int) or s < 0 for s in stock)
    ):
        raise ValueError("stock must match coins and be non-negative")

    # ---- Initialize DP table ----
    n = len(coins)
    INF = float("inf")

    dp = [[INF] * (amount + 1) for _ in range(n + 1)]

    # Store how many coins of each type were chosen
    choice = [[-1] * (amount + 1) for _ in range(n + 1)]

    dp[0][0] = 0

    # ---- Fill DP table ----
    for i in range(1, n + 1):

        coin = coins[i - 1]
        available = stock[i - 1]

        for current in range(amount + 1):

            # Try using 0, 1, 2, ... available coins
            max_coins = min(available, current // coin)

            for k in range(max_coins + 1):

                previous_amount = current - (k * coin)

                if dp[i - 1][previous_amount] != INF:

                    candidate = dp[i - 1][previous_amount] + k

                    if candidate < dp[i][current]:

                        dp[i][current] = candidate
                        choice[i][current] = k

    # ---- Check if change is possible ----
    if dp[n][amount] == INF:
        return None, []

    # ---- Reconstruct optimal solution ----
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
