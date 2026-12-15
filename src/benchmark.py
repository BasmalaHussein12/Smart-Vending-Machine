"""
benchmark.py  (Student 4)

Measures the running time of Greedy vs DP coin change on the same inputs,
saves the results to CSV and draws a comparison graph.

Run from the project root:
    python -m src.benchmark
or directly:
    python src/benchmark.py
"""

import csv
import os
import time

try:                                    # run as a package: python -m src.benchmark
    from src.greedy import greedy_change
    from src.dp import dp_change
except ImportError:                     # run directly: python src/benchmark.py
    from greedy import greedy_change
    from dp import dp_change

# ---------------- Settings ----------------
REPEATS = 10  # each measurement is repeated and averaged

# Each coin set has its own amounts (default coins are multiples of 25).
COIN_SETS = {
    "default": {
        "coins": [25, 50, 100, 500, 1000, 2000],
        "amounts": [25, 100, 500, 1000, 5000, 10000, 25000, 50000, 100000],
    },
    "counterexample": {
        "coins": [1, 3, 4],
        "amounts": [6, 10, 50, 100, 500, 1000, 5000, 10000, 50000],
    },
}

RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
CSV_PATH = os.path.join(RESULTS_DIR, "benchmark_results.csv")
PNG_PATH = os.path.join(RESULTS_DIR, "benchmark_graph.png")


def time_function(func, amount, coins, repeats=REPEATS):
    """Return (average_seconds, result) of func(amount, coins)."""
    total = 0.0
    result = None
    for _ in range(repeats):
        start = time.perf_counter()
        result = func(amount, coins)
        total += time.perf_counter() - start
    return total / repeats, result


def run_benchmark():
    rows = []
    for set_name, cfg in COIN_SETS.items():
        coins = cfg["coins"]
        for amount in cfg["amounts"]:
            g_time, g_res = time_function(greedy_change, amount, coins)
            d_time, d_res = time_function(dp_change, amount, coins)

            g_count, g_coins = g_res
            d_count, d_coins = d_res  # (None, []) when impossible -> handled below

            if d_count is None:
                optimal = "no solution" if g_count is None else "greedy only?!"
            elif g_count is None:
                optimal = "greedy failed"
            else:
                optimal = "yes" if g_count == d_count else "no"

            rows.append({
                "coin_set": set_name,
                "amount": amount,
                "greedy_time_ms": g_time * 1000,
                "dp_time_ms": d_time * 1000,
                "greedy_coins": g_count,
                "dp_coins": d_count,
                "greedy_optimal": optimal,
            })
            print(f"[{set_name:14}] amount={amount:>7}  "
                  f"greedy={g_time*1000:9.4f} ms  dp={d_time*1000:10.4f} ms  "
                  f"coins(g/dp)={g_count}/{d_count}  optimal={optimal}")
    return rows


def save_csv(rows):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved CSV   -> {os.path.normpath(CSV_PATH)}")


def save_graph(rows):
    import matplotlib
    matplotlib.use("Agg")  # no window needed, just save the file
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, len(COIN_SETS), figsize=(7 * len(COIN_SETS), 5))
    if len(COIN_SETS) == 1:
        axes = [axes]

    for ax, (set_name, cfg) in zip(axes, COIN_SETS.items()):
        subset = [r for r in rows if r["coin_set"] == set_name]
        amounts = [r["amount"] for r in subset]
        ax.plot(amounts, [r["greedy_time_ms"] for r in subset],
                marker="o", label="Greedy")
        ax.plot(amounts, [r["dp_time_ms"] for r in subset],
                marker="s", label="DP")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("Amount (log scale)")
        ax.set_ylabel("Average running time in ms (log scale)")
        ax.set_title(f"Greedy vs DP  -  coins = {cfg['coins']}")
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
