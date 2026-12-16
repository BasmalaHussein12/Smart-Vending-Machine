# Smart Vending Machine

**Basics of Algorithms: Greedy vs. Dynamic Programming**

A change-making engine for vending machines at Alexandria University. It returns change using as few coins as possible, with a limited stock of each coin. All algorithm amounts are integers in piasters (100 piasters = 1 EGP).

Default coins: `{25, 50, 100, 500, 1000, 2000}`

## Features

- Greedy and Dynamic Programming solutions, unlimited and limited stock
- Reconstruction of the coins from the DP table
- Prints `Exact change only` and cancels the sale when change cannot be given
- Coin stock goes down after every sale (it resets when the program restarts)
- Runtime benchmark and DP table visualizations

## Setup

Requires Python 3.8+.

```bash
pip install -r requirements.txt
```

## How to run

Run every command from the project root.

| Command | What it does |
|---|---|
| `python -m src.main` | Vending machine |
| `python -m pytest` | Tests |
| `python -m src.counterexample` | Shows where Greedy fails |
| `python -m src.benchmark` | Timing, saves CSV and graph to `results/` |
| `python -m src.dp_visualization` | DP table and heatmap (unlimited coins) |
| `python -m src.dp_visualization 6 1 3 4` | Same, with amount first, then coins |
| `python -m src.dp_step` | Limited-stock DP table, one coin row per Enter |

## Project structure

| File | Contents |
|---|---|
| `src/config.py` | Coins, stock, products |
| `src/greedy.py` | Greedy algorithm |
| `src/dp.py` | Dynamic Programming algorithm |
| `src/limited_stock.py` | Both algorithms with limited stock |
| `src/main.py` | Terminal interface |
| `src/counterexample.py` | Greedy counterexample |
| `src/benchmark.py` | Runtime measurements |
| `src/dp_visualization.py` | DP table visualization |
| `src/dp_step.py` | Step-by-step DP table |
| `tests/` | Unit tests |
| `docs/` | Analysis and benchmarking notes |

## Greedy is not always optimal

Coins `{1, 3, 4}`, amount `6`:

- Greedy: `4 + 1 + 1` (3 coins)
- DP: `3 + 3` (2 coins)

With limited stock, coins `{500, 200, 100}`, stock `{1, 3, 0}`, amount `600`: Greedy fails, while DP returns `200 + 200 + 200`.

## Complexity

`A` = amount, `n` = number of coin types, `k` = coins returned.

| Algorithm | Time | Space |
|---|---|---|
| Greedy | `O(n log n + k)` | `O(n + k)` |
| DP | `O(A × n)` | `O(A + n)` |
| Limited-stock DP | `O(A × Σ min(stock, A / coin))` summed over coin types | `O(n × A)` |

## Conclusion

Greedy is much faster and is optimal for the default coins, where each coin divides the next. It is not correct for every coin system, so we recommend **Dynamic Programming** for a machine whose coins may change.


Developed by a team of students from the Faculty of Science, Alexandria University, as part of the **Design and Analysis of Algorithms** course.

Team Members:
- Basmala Hussein
- Roaa Haitham Hamada 
- Habiba Ahmed Gomaa
- Habiba Hossam Mohamed 
- Sarah Hany 

