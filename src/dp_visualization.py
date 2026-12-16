
"""Visualize the Unbounded Dynamic Programming table."""

import os
import sys

from src.dp import dp_change, build_dp_table

RESULTS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..",
    "results"
)


def path_to(amount, choice):
    """Reconstruct the coins used for a specific amount."""

    used = []

    while amount > 0 and choice[amount] is not None:
        coin = choice[amount]
        used.append(coin)
        amount -= coin

    return used


def print_table(amount, coins, dp, choice):
    print(f"\nDP table | coins = {sorted(coins)} | amount = {amount}")
    print("-" * 60)
    print(f"{'Amount':>8} | {'Min Coins':>10} | {'Choice':>8} | Coins Used")
    print("-" * 60)

    for current in range(amount + 1):
        value = "inf" if dp[current] == float("inf") else dp[current]
        coin = "-" if choice[current] is None else choice[current]

        used = (
            sorted(path_to(current, choice), reverse=True)
            if dp[current] != float("inf")
            else "-"
        )

        print(
            f"{current:>8} | {str(value):>10} | "
            f"{str(coin):>8} | {used}"
        )

    print("-" * 60)


def save_heatmap(amount, coins, dp, choice):
    import matplotlib
    matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    finite = [value for value in dp if value != float("inf")]
    max_value = max(finite) if finite else 1

    fig_width = max(6, min(0.55 * (amount + 1), 24))
    fig, ax = plt.subplots(figsize=(fig_width, 2.8))

    values = [[
        value if value != float("inf") else max_value + 1
        for value in dp
    ]]

    image = ax.imshow(
        values,
        cmap="YlOrRd",
        aspect="auto",
        vmin=0,
        vmax=max_value + 1
    )

    for current in range(amount + 1):
        label = (
            "inf"
            if dp[current] == float("inf")
            else str(dp[current])
        )

        coin = (
            ""
            if choice[current] is None
            else f"\n(+{choice[current]})"
        )

        ax.text(
            current,
            0,
            label + coin,
            ha="center",
            va="center",
            fontsize=9
        )

    ax.set_xticks(range(amount + 1))
    ax.set_yticks([])
    ax.set_xlabel("Amount")
    ax.set_title(
        f"Unbounded DP: Minimum Coins | Coins = {sorted(coins)}"
    )

    fig.colorbar(image, ax=ax, label="Minimum coins")
    fig.tight_layout()

    os.makedirs(RESULTS_DIR, exist_ok=True)

    filename = (
        "dp_table_"
        + "-".join(str(coin) for coin in sorted(coins))
        + f"_{amount}.png"
    )

    path = os.path.normpath(os.path.join(RESULTS_DIR, filename))

    fig.savefig(path, dpi=150)
    plt.close(fig)

    print(f"Saved visualization -> {path}")


def visualize(amount, coins):
    dp, choice = build_dp_table(amount, coins)

    print_table(amount, coins, dp, choice)

    count, used = dp_change(amount, coins)

    expected = None if dp[amount] == float("inf") else dp[amount]

    if count != expected:
        raise AssertionError("Visualization table does not match DP result.")

    print(f"\nDP verification: count={count}, coins={used} -> OK")

    save_heatmap(amount, coins, dp, choice)


def main():
    if len(sys.argv) >= 3:
        amount = int(sys.argv[1])
        coins = [int(value) for value in sys.argv[2:]]
        visualize(amount, coins)
    else:
        visualize(6, [1, 3, 4])
        visualize(11, [1, 5, 6])


if __name__ == "__main__":
    main()
