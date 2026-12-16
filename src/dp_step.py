"""Show the limited-stock DP table filling up, one coin row at a time."""

from src.limited_stock import dp_change_limited

INF = float("inf")


def show_steps(amount, coins, stock):
    previous = [0] + [INF] * amount
    header = "".join(f"{a:>4}" for a in range(amount + 1))
    print(f"coins={coins} stock={stock} amount={amount}\n")
    print(f"{'amount':<14}{header}")

    def show(label, row):
        cells = "".join(f"{'-' if v == INF else v:>4}" for v in row)
        print(f"{label:<14}{cells}")

    show("no coins", previous)

    for coin, available in zip(coins, stock):
        input(f"\nPress Enter to add coin {coin} (stock {available})...")
        row = []
        for a in range(amount + 1):
            options = [previous[a - k * coin] + k
                       for k in range(min(available, a // coin) + 1)]
            row.append(min(options))
        show(f"+ coin {coin}", row)
        previous = row

    count, used = dp_change_limited(amount, coins, stock)
    print("\nExact change only" if count is None else f"\nAnswer: {count} coins {used}")


if __name__ == "__main__":
    show_steps(6, [4, 3, 1], [1, 2, 2])
