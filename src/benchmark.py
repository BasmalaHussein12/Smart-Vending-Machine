
"""Benchmark Greedy vs Dynamic Programming coin change."""

import csv
import os
import time

from src.config import DEFAULT_COINS
from src.greedy import greedy_change
from src.dp import dp_change


REPEATS = 10

COIN_SETS = {
    "default": {
        "coins": DEFAULT_COINS,
        "amounts": [
            25, 100, 500, 1000, 5000,
            10000, 25000, 50000, 100000
        ],
    },
    "counterexample": {
        "coins": [1, 3, 4],
        "amounts": [
            6, 10, 50, 100, 500,
            1000, 5000, 10000, 50000
        ],
    },
}

RESULTS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..",
    "results"
)

CSV_PATH = os.path.join(RESULTS_DIR, "benchmark_results.csv")
PNG_PATH = os.path.join(RESULTS_DIR, "benchmark_graph.png")


def time_function(func, amount, coins, repeats=REPEATS):
    """Return average execution time and the last function result."""

    if repeats <= 0:
        raise ValueError("Repeats must be positive.")

    total = 0.0
    result = None

    for _ in range(repeats):
        start = time.perf_counter()
        result = func(amount, coins)
        total += time.perf_counter() - start

    return total / repeats, result


def run_benchmark():
    rows = []

    for set_name, config in COIN_SETS.items():
        coins = config["coins"]

        for amount in config["amounts"]:
            greedy_time, greedy_result = time_function(
                greedy_change, amount, coins
            )

            dp_time, dp_result = time_function(
                dp_change, amount, coins
            )

            greedy_count, _ = greedy_result
            dp_count, _ = dp_result

            if dp_count is None:
                optimal = "no solution"
            elif greedy_count is None:
                optimal = "greedy failed"
            else:
                optimal = "yes" if greedy_count == dp_count else "no"

            row = {
                "coin_set": set_name,
                "amount": amount,
                "greedy_time_ms": greedy_time * 1000,
                "dp_time_ms": dp_time * 1000,
                "greedy_coins": greedy_count,
                "dp_coins": dp_count,
                "greedy_optimal": optimal,
            }

            rows.append(row)

            print(
                f"[{set_name:14}] amount={amount:>7} "
                f"greedy={greedy_time * 1000:9.4f} ms "
                f"dp={dp_time * 1000:10.4f} ms "
                f"coins(g/dp)={greedy_count}/{dp_count} "
                f"optimal={optimal}"
            )

    return rows


def save_csv(rows):
    if not rows:
        print("No benchmark results to save.")
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSaved CSV -> {os.path.normpath(CSV_PATH)}")


def save_graph(rows):
    if not rows:
        print("No benchmark results to plot.")
        return

    import matplotlib
    matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(
        1,
        len(COIN_SETS),
        figsize=(7 * len(COIN_SETS), 5)
    )

    if len(COIN_SETS) == 1:
        axes = [axes]

    for ax, (set_name, config) in zip(axes, COIN_SETS.items()):
        subset = [
            row for row in rows
            if row["coin_set"] == set_name
        ]

        amounts = [row["amount"] for row in subset]

        ax.plot(
            amounts,
            [row["greedy_time_ms"] for row in subset],
            marker="o",
            label="Greedy"
        )

        ax.plot(
            amounts,
            [row["dp_time_ms"] for row in subset],
            marker="s",
            label="Dynamic Programming"
        )

        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("Amount")
        ax.set_ylabel("Average execution time (ms)")
        ax.set_title(f"Greedy vs DP - Coins = {config['coins']}")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()

    fig.tight_layout()

    os.makedirs(RESULTS_DIR, exist_ok=True)
    fig.savefig(PNG_PATH, dpi=150)
    plt.close(fig)

    print(f"Saved graph -> {os.path.normpath(PNG_PATH)}")


def main():
    rows = run_benchmark()
    save_csv(rows)
    save_graph(rows)


if __name__ == "__main__":
    main()
