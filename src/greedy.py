
"""Greedy coin change algorithms."""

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


def greedy_change(amount, coins=None):
    """
    Calculate change using the Unbounded Greedy algorithm.

    Returns:
        (number_of_coins, used_coins)
        (None, []) if exact change is impossible.
    """

    _validate_amount(amount)

    if coins is None:
        coins = DEFAULT_COINS

    _validate_coins(coins)

    remaining = amount
    used = []

    for coin in sorted(coins, reverse=True):
        number = remaining // coin

        if number:
            used.extend([coin] * number)
            remaining -= number * coin

    if remaining != 0:
        return None, []

    return len(used), used
