
"""Shared configuration for the Smart Vending Machine."""

# All monetary values used by algorithms are in piasters.
DEFAULT_COINS = [25, 50, 100, 500, 1000, 2000]

# Available stock for each denomination.
# Each index corresponds to the same index in DEFAULT_COINS.
DEFAULT_STOCK = [20, 20, 20, 10, 10, 5]

# Product prices are stored in EGP.
PRODUCTS = {
    "Water": 10.00,
    "Juice": 15.00,
    "Chips": 20.00,
    "Chocolate": 25.00,
    "Coffee": 30.00,
    "Soda": 18.00,
}
