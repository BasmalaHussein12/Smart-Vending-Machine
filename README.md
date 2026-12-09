# Greedy Algorithm — Smart Vending Machine

Part of the **Smart Vending Machine** project (Basics of Algorithms: Greedy vs. Dynamic Programming).

When a student pays more than the price of a snack, the machine must return the change using **as few coins as possible**. This module implements the **greedy** solution.

All amounts are in **piasters** (100 piasters = 1 EGP), so only integers are used.

Default coin system: `{25, 50, 100, 500, 1000, 2000}`

---

## How it works

At every step, take the **largest coin that still fits** in the remaining amount. Repeat until nothing is left.

Example: amount = `175`

| Step | Largest coin that fits | Remaining after taking it |
|------|------------------------|---------------------------|
| 1    | 100                    | 75                        |
| 2    | 50                     | 25                        |
| 3    | 25                     | 0                         |

Result: `3` coins → `[100, 50, 25]`

If something is left over at the end (for example `30`, because the smallest coin is `25`), exact change is impossible and the function returns `(None, [])`.

---

## Files

| File        | Description                                            |
|-------------|--------------------------------------------------------|
| `greedy.py` | The algorithm, input validation, and tests             |

---

## Usage

```python
from greedy import greedy_change

count, coins = greedy_change(175)
print(count, coins)          # 3 [100, 50, 25]

count, coins = greedy_change(30)
print(count, coins)          # None []   (no exact change possible)

# Custom coin system
count, coins = greedy_change(6, [1, 3, 4])
print(count, coins)          # 3 [4, 1, 1]
```

### Return format (shared interface for the team)

| Case              | Return value                         |
|-------------------|--------------------------------------|
| Solution exists   | `(count, used_coins)` e.g. `(3, [100, 50, 25])` |
| No exact change   | `(None, [])`                         |
| Invalid input     | raises `ValueError` (negative amount, non-integer amount, or coins that are empty / non-positive / non-integer) |

### Bonus: limited stock

```python
from greedy import greedy_change_limited

# coins:  25, 50, 100   |   stock: 2, 1, 1
greedy_change_limited(150, [25, 50, 100], [2, 1, 1])   # (2, [100, 50])
greedy_change_limited(75,  [50, 100],     [1, 1])      # (None, [])
```

The function never prints. When it returns `(None, [])`, the caller (e.g. `main.py`) decides how to show the **"exact change only"** message.

---

## Complexity

Let `n` = number of coin types and `k` = number of coins returned.

| Measure | Complexity | Why |
|---------|------------|-----|
| Time    | `O(n log n + k)` | Sorting the coins costs `O(n log n)`, the loop over coins is `O(n)`, and building the result list is `O(k)`. |
| Space   | `O(k)`     | Only the list of used coins (plus a sorted copy of the coin list). |

With the default system `n = 6` is fixed, so the running time does **not** grow with the amount.

---

## Limitation: greedy is not always optimal

Greedy is fast, but it can fail for some coin systems.

Coins `{1, 3, 4}`, amount `6`:

- Greedy: `4 + 1 + 1` → **3 coins**
- Optimal: `3 + 3` → **2 coins**

For the default Egyptian system, greedy gives the optimal answer on the amounts tested. The counterexample and the comparison with Dynamic Programming are covered by the other parts of the project.

---

## Running the tests

```bash
python greedy.py
```

The tests cover normal amounts, the edge case `0`, impossible amounts (`10`, `30`, `110`), invalid input, the `{1,3,4}` example, and the limited-stock version (including duplicate coin types and a coin value of `0`).

---

## Author
Habiba Hossam — Greedy Algorithm
