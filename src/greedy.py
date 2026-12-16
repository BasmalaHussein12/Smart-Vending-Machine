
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


def greedy_change(amount, coins=None):
    """
    Calculate change using the Greedy algorithm.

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

    coin_stock = sorted(
        zip(coins, stock),
        reverse=True
    )

    for coin, available in coin_stock:
        number = min(remaining // coin, available)

        if number:
            used.extend([coin] * number)
            remaining -= number * coin

    if remaining != 0:
        return None, []

    return len(used), used
