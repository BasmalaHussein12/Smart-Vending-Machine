# Performance Benchmarking & DP Visualization

**Owner:** Student 4
**Files:** `src/benchmark.py`, `src/dp_visualization.py`, `results/`

This part of the project measures how fast the Greedy and Dynamic Programming (DP) coin change algorithms run, compares the measurements with the theoretical complexity, and visualizes how the DP table is built.

---

## 1. Requirements

- Python 3.8+
- `matplotlib` (`pip install matplotlib`)

## 2. How to run

Run all commands from the project root:

```bash
python -m src.benchmark                     # run the benchmark, save CSV + graph
python -m src.dp_visualization              # default examples: {1,3,4} -> 6 and {1,5,6} -> 11
python -m src.dp_visualization 6 1 3 4      # custom: amount first, then the coins
```

## 3. Output files

All outputs are written to the `results/` folder (created automatically).

| File | Produced by | Description |
|------|-------------|-------------|
| `results/benchmark_results.csv` | `benchmark.py` | Average running time and number of coins for each algorithm |
| `results/benchmark_graph.png` | `benchmark.py` | Running time of Greedy vs DP (log-log scale) |
| `results/dp_table_<coins>_<amount>.png` | `dp_visualization.py` | Heatmap of the DP table |

---

## 4. Benchmarking method (`benchmark.py`)

- Both algorithms run on the **same input** (same amount and same coin set).
- Time is measured with `time.perf_counter()`.
- Each measurement is repeated **10 times** and the **average** is reported, because a single run is too noisy.
- Two coin sets are tested:
  - **default**: `[25, 50, 100, 500, 1000, 2000]`, amounts from 25 to 100,000.
  - **counterexample**: `[1, 3, 4]`, amounts from 6 to 50,000.
- Cases where no solution exists (`(None, [])`) are handled without crashing.
- The CSV has a `greedy_optimal` column showing whether Greedy used the same number of coins as DP.

### CSV columns

`coin_set, amount, greedy_time_ms, dp_time_ms, greedy_coins, dp_coins, greedy_optimal`

## 5. Results

The running-time graph is saved at `results/benchmark_graph.png`.

Sample measurements (default coin set). Exact numbers depend on the machine, but the trend is the same everywhere.

| Amount | Greedy (ms) | DP (ms) | Coins (Greedy / DP) | Greedy optimal? |
|-------:|------------:|--------:|:-------------------:|:---------------:|
| 100 | 0.0010 | 0.0118 | 1 / 1 | yes |
| 1,000 | 0.0010 | 0.1766 | 1 / 1 | yes |
| 10,000 | 0.0012 | 2.5211 | 5 / 5 | yes |
| 100,000 | 0.0027 | 28.6121 | 50 / 50 | yes |

For the coin set `{1, 3, 4}`, Greedy is **not** always optimal:

| Amount | Greedy coins | DP coins | Greedy optimal? |
|-------:|:------------:|:--------:|:---------------:|
| 6 | 3 | 2 | no |
| 10 | 4 | 3 | no |
| 50 | 14 | 13 | no |

## 6. Analysis: results vs theory

| | Greedy | DP |
|---|---|---|
| Time complexity | O(k log k) to sort the k coins, then O(k) to scan them (plus O(number of coins used) to build the output list) | O(amount × k) |
| Space complexity | O(number of coins used) | O(amount) |
| Always optimal? | No (fails for `{1, 3, 4}`, amount 6) | Yes |

- **Greedy** stays almost flat as the amount grows. With a fixed small coin set, the work barely depends on the amount, which matches the theory.
- **DP** grows roughly **linearly** with the amount: multiplying the amount by 10 multiplies the time by about 10 (for example 2.52 ms at 10,000 vs 28.6 ms at 100,000). This matches O(amount × k).
- On the log-log graph, the DP line has a slope close to 1, while the Greedy line is nearly flat.
- **Trade-off:** Greedy is much faster, but it only guarantees an optimal answer for some coin systems (such as the default one). DP is slower, but it is correct for any coin set.

## 7. DP visualization (`dp_visualization.py`)

For a given amount and coin set, the script:

1. Builds the DP table: `dp[a]` is the minimum number of coins for amount `a`, and `choice[a]` is the last coin used to reach it.
2. Prints the table in the terminal together with the coins used for every amount.
3. Saves a heatmap image of the table.
4. Checks its table against `dp.dp_change` and prints `OK` if they agree.

Example for coins `{1, 3, 4}` and amount `6`:

| amount | dp[amount] | choice | coins used |
|-------:|-----------:|-------:|------------|
| 0 | 0 | - | [] |
| 1 | 1 | 1 | [1] |
| 2 | 2 | 1 | [1, 1] |
| 3 | 1 | 3 | [3] |
| 4 | 1 | 4 | [4] |
| 5 | 2 | 1 | [4, 1] |
| 6 | 2 | 3 | [3, 3] |

The `choice` array is what lets us reconstruct the solution: start at 6, take coin 3, move to 3, take coin 3, reach 0, giving `[3, 3]`.

The heatmap for this example is saved at `results/dp_table_1-3-4_6.png`.

## 8. Notes

- `dp.py` does not return its internal table, so `dp_visualization.py` rebuilds it with the same logic (`build_dp_table`). If `dp_change` changes, the built-in check will report `MISMATCH!`.
- `counterexample.py` defines its own `greedy_change` / `dp_change` with a different parameter order `(coins, amount)`. The benchmark only imports from `greedy.py` and `dp.py`.
