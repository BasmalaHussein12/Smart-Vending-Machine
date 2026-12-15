"""
dp_visualization.py  (Student 4)

Shows how the DP table is filled for the coin change problem:
  - formatted table in the terminal (amount, min coins, chosen coin, path)
  - a picture saved to results/dp_table_<coins>_<amount>.png

Run from the project root:
    python -m src.dp_visualization
    python -m src.dp_visualization 6 1 3 4        # amount=6, coins={1,3,4}
or directly:
    python src/dp_visualization.py
"""

import os
import sys

try:
    from src.dp import dp_change
except ImportError:
    from dp import dp_change

RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")


def build_dp_table(amount, coins):
    """
    Rebuild the same table used inside dp.dp_change (same logic and loop order).
    dp.py does not return its table, so we build it here for visualization.
    Returns (dp, choice): dp[a] = min coins for a (inf if impossible),
    choice[a] = last coin used to reach a (None if impossible / a == 0).
    """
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


def path_to(a, choice):
    """Follow the choice array back from amount a down to 0."""
    coins_used = []
    while a > 0 and choice[a] is not None:
        coins_used.append(choice[a])
        a -= choice[a]
    return coins_used


def print_table(amount, coins, dp, choice):
    print(f"\nDP table  |  coins = {sorted(coins)}  |  amount = {amount}")
    print("-" * 52)
    print(f"{'amount':>8} | {'dp[amount]':>10} | {'choice':>7} | coins used")
    print("-" * 52)
    for a in range(amount + 1):
        d = "inf" if dp[a] == float("inf") else dp[a]
        c = "-" if choice[a] is None else choice[a]
        used = sorted(path_to(a, choice), reverse=True) if dp[a] != float("inf") else "-"
        print(f"{a:>8} | {str(d):>10} | {str(c):>7} | {used}")
    print("-" * 52)


def save_heatmap(amount, coins, dp, choice):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    finite = [v for v in dp if v != float("inf")]
    max_val = max(finite) if finite else 1

    fig_w = max(6, min(0.55 * (amount + 1), 24))
    fig, ax = plt.subplots(figsize=(fig_w, 2.8))

    # impossible amounts are drawn as max_val + 1 (darkest cell)
    values = [[(v if v != float("inf") else max_val + 1) for v in dp]]
    im = ax.imshow(values, cmap="YlOrRd", aspect="auto", vmin=0, vmax=max_val + 1)

    for a in range(amount + 1):
        label = "inf" if dp[a] == float("inf") else str(dp[a])
        ch = "" if choice[a] is None else f"\n(+{choice[a]})"
        ax.text(a, 0, label + ch, ha="center", va="center", fontsize=9)

    ax.set_xticks(range(amount + 1))
    ax.set_yticks([])
    ax.set_xlabel("Amount")
    ax.set_title(f"DP table: min coins per amount (and last coin chosen)  -  coins = {sorted(coins)}")
    fig.colorbar(im, ax=ax, label="min coins", fraction=0.04, pad=0.04)
    fig.tight_layout()

    os.makedirs(RESULTS_DIR, exist_ok=True)
    name = "dp_table_" + "-".join(str(c) for c in sorted(coins)) + f"_{amount}.png"
    path = os.path.normpath(os.path.join(RESULTS_DIR, name))
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved picture -> {path}")


def visualize(amount, coins):
    dp, choice = build_dp_table(amount, coins)
    print_table(amount, coins, dp, choice)

    # Sanity check against Student 2's real implementation
    count, used = dp_change(amount, coins)
    expected = None if dp[amount] == float("inf") else dp[amount]
    status = "OK" if count == expected else "MISMATCH!"
    print(f"Check vs dp.dp_change: count={count}, coins={used}  ->  {status}")

    save_heatmap(amount, coins, dp, choice)


def main():
    if len(sys.argv) >= 3:
        amount = int(sys.argv[1])
        coins = [int(c) for c in sys.argv[2:]]
        visualize(amount, coins)
    else:
        visualize(6, [1, 3, 4])         # the counterexample from Student 3
        visualize(11, [1, 5, 6])        # a second small example


if __name__ == "__main__":
    main()
