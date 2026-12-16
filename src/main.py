
"""Terminal-based Smart Vending Machine."""

from decimal import Decimal, InvalidOperation

from src.config import DEFAULT_COINS, DEFAULT_STOCK, PRODUCTS
from src.limited_stock import greedy_change_limited
from src.limited_stock import dp_change_limited



# Stock of this running machine: it goes down after every sale.
coin_stock = list(DEFAULT_STOCK)


def display_products():
    """Display available products and their prices."""

    print("\n========== AVAILABLE PRODUCTS ==========")

    for index, (name, price) in enumerate(PRODUCTS.items(), start=1):
        print(f"{index}. {name:<15} {price:.2f} EGP")

    print("=========================================")


def display_inventory():
    """Display the available coin stock."""

    print("\n========== COIN INVENTORY ==========")

    for coin, quantity in zip(DEFAULT_COINS, coin_stock):
        print(f"{coin:>5} piasters : {quantity} coins")

    print("====================================")


def get_payment():
    """Read and validate payment from the user."""

    while True:
        value = input("\nEnter payment amount (EGP): ").strip()

        try:
            amount = Decimal(value)

            if not amount.is_finite() or amount < 0:
                print("Please enter a non-negative amount.")
                continue

            piasters = amount * 100

            if piasters != piasters.to_integral_value():
                print("Payment can have at most 2 decimal places.")
                continue

            return int(piasters)

        except InvalidOperation:
            print("Invalid input. Please enter a valid number.")


def display_result(name, result):
    """Display the result of an algorithm."""

    count, used_coins = result

    print(f"\n--- {name} ---")

    if count is None:
        print("Exact change only")
        return

    print(f"Minimum coins used: {count}")

    if count == 0:
        print("No change required.")
    else:
        print("Coins used:", used_coins)


def compare_results(greedy_result, dp_result):
    """Compare Greedy and Dynamic Programming results."""

    greedy_count = greedy_result[0]
    dp_count = dp_result[0]

    print("\n========== COMPARISON ==========")

    if greedy_count is None and dp_count is None:
        print("Neither algorithm found an exact solution.")

    elif greedy_count is None:
        print("DP found a solution, but Greedy could not.")

    elif dp_count is None:
        print("Greedy found a solution, but DP could not.")

    elif greedy_count == dp_count:
        print("Both algorithms used the same number of coins.")

    elif greedy_count > dp_count:
        print("DP found a solution using fewer coins.")

    else:
        print("Greedy used fewer coins than DP. Check the implementations.")

    print("================================")


def process_transaction():
    """Handle one vending machine transaction."""

    display_products()

    products = list(PRODUCTS.items())

    while True:
        choice = input("\nSelect product number: ").strip()

        if not choice.isdigit():
            print("Please enter a valid product number.")
            continue

        index = int(choice)

        if 1 <= index <= len(products):
            product_name, price_egp = products[index - 1]
            break

        print("Invalid product number. Try again.")

    price_piasters = int(Decimal(str(price_egp)) * 100)

    print(f"\nSelected product: {product_name}")
    print(f"Product price: {price_egp:.2f} EGP")

    payment = get_payment()

    if payment < price_piasters:
        print("\nInsufficient payment!")
        print(f"Required: {price_egp:.2f} EGP")
        print(f"Paid: {payment / 100:.2f} EGP")
        return

    change = payment - price_piasters

    print("\n========== TRANSACTION ==========")
    print(f"Product: {product_name}")
    print(f"Price: {price_egp:.2f} EGP")
    print(f"Payment: {payment / 100:.2f} EGP")
    print(f"Change: {change} piasters ({change / 100:.2f} EGP)")
    print("=================================")

    print("\nChoose algorithm:")
    print("1. Greedy")
    print("2. Dynamic Programming")
    print("3. Compare Both")

    while True:
        algorithm = input("\nYour choice: ").strip()

        if algorithm in ("1", "2", "3"):
            break

        print("Invalid choice. Select 1, 2, or 3.")

    greedy_result = None
    dp_result = None

    if algorithm in ("1", "3"):
        greedy_result = greedy_change_limited(
            change, DEFAULT_COINS, coin_stock
        )
        display_result("GREEDY", greedy_result)

    if algorithm in ("2", "3"):
        dp_result = dp_change_limited(
            change, DEFAULT_COINS, coin_stock
        )
        display_result("DYNAMIC PROGRAMMING", dp_result)

    if algorithm == "3":
        compare_results(greedy_result, dp_result)

    # Dispense once: prefer the DP answer when both were computed.
    count, used = dp_result if dp_result is not None else greedy_result

    if count is None:
        print("\nTransaction cancelled. Your payment is returned.")
        return

    for coin in used:
        coin_stock[DEFAULT_COINS.index(coin)] -= 1


def main():
    """Main application menu."""

    print("\n========================================")
    print("       SMART VENDING MACHINE")
    print("       Greedy vs Dynamic Programming")
    print("========================================")

    while True:

        print("\nMain Menu")
        print("1. Buy a product")
        print("2. View coin inventory")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            process_transaction()

        elif choice == "2":
            display_inventory()

        elif choice == "3":
            print("\nThank you for using Smart Vending Machine!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
