DEFAULT_COINS = [25, 50, 100, 500, 1000, 2000]


def greedy_change(amount, coins=None):
    """Return (number_of_coins, list_of_coins), or (None, []) if impossible."""

    
    if coins is None:
        coins = DEFAULT_COINS

    # ---- Input validation ----
    if not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer")
    if not coins or any((not isinstance(c, int)) or c <= 0 for c in coins):
        raise ValueError("Coins must be a non-empty list of positive integers")

    remaining = amount   # how much change we still need to give
    used = []            # coins we have chosen so far
  
    for coin in sorted(coins, reverse=True):

        num = remaining // coin

        if num:
            used.extend([coin] * num)
            remaining -= num * coin

    if remaining != 0:
        return None, []

    return len(used), used


def greedy_change_limited(amount, coins, stock):
    
    if not isinstance(amount, int) or amount < 0:
        raise ValueError("Amount must be a non-negative integer")
    # Same coin check as greedy_change (also prevents ZeroDivisionError in remaining // coin)
    if not coins or any((not isinstance(c, int)) or c <= 0 for c in coins):
        raise ValueError("Coins must be a non-empty list of positive integers")
    if len(coins) != len(stock) or any(s < 0 for s in stock):
        raise ValueError("stock must match coins and be non-negative")

    remaining = amount
    used = []

    # Sort (coin, stock) pairs together by coin value, largest first
    for coin, available in sorted(zip(coins, stock), reverse=True):
        # Take as many as fit, but not more than the machine has
        num = min(remaining // coin, available)
        if num:
            used.extend([coin] * num)
            remaining -= num * coin

    # No printing here: the caller (main.py) decides how to show "exact change only"
    if remaining != 0:
        return None, []
    return len(used), used
