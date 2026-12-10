# Coin Change: Greedy vs. Dynamic Programming Analysis

## 1. Why Greedy Fails (Non-Optimality Counterexample)
A greedy coin-change algorithm repeatedly picks the largest coin denomination that does not exceed the remaining target amount. This locally optimal choice does not guarantee a globally optimal (minimum number of coins) solution for arbitrary coin systems.

### Counterexample
* **Coins set:** `{1, 3, 4}`
* **Target amount:** `6`

#### Greedy Trace
1. Remaining amount is `6`. Largest coin $\le 6$ is `4` $\rightarrow$ pick `4`, remaining becomes `2`.
2. Remaining amount is `2`. Largest coin $\le 2$ is `1` $\rightarrow$ pick `1`, remaining becomes `1`.
3. Remaining amount is `1`. Largest coin $\le 1$ is `1` $\rightarrow$ pick `1`, remaining becomes `0`.
* **Greedy solution:** `[4, 1, 1]` (**3 coins**).

#### Optimal (DP) Solution
* By combining two coins of `3`, we get `[3, 3]` (**2 coins**), which uses fewer coins than Greedy's 3 coins.

---

## 2. Correctness Analysis

### Why Greedy Is Not Optimal in General
Greedy relies on the **greedy-choice property** (choosing the largest coin is always part of an optimal solution). For `{1, 3, 4}` and target `6`, choosing `4` blocks the better combination `[3, 3]` and forces extra `1`s. Even when a coin system is canonical for some targets, a single counterexample proves it is not optimal for all inputs.

### Why Dynamic Programming Is Optimal
Minimum-coin-change satisfies **optimal substructure**: an optimal way to make amount $s$ using minimum coins must consist of an optimal solution for some subproblem $s - c$ plus one coin $c$ (for a valid denomination $c \le s$).

Let $\text{dp}[s]$ be the minimum number of coins required to form amount $s$:
$$\text{dp}[0] = 0$$
$$\text{dp}[s] = 1 + \min_{\substack{c \in \text{coins} \\ c \le s}} \text{dp}[s - c] \quad \text{for } s \ge 1$$

* **Base case:** Amount `0` requires `0` coins.
* **Transitions:** Computing bottom-up from $s = 1$ to `amount` guarantees that every subproblem $\text{dp}[s - c]$ is already solved optimally before computing $\text{dp}[s]$.
* **Reconstruction:** Tracking `parent[s]` stores the last coin used to reach the minimum for $s$, allowing exact reconstruction of the coins.

---

## 3. Complexity Analysis

Let $n$ be the number of coin denominations (`len(coins)`) and $A$ be the target `amount`:

| Algorithm | Time Complexity | Space Complexity | Notes |
| :--- | :--- | :--- | :--- |
| **Greedy** | $O(n \log n + k)$ | $O(n + k)$ | Sorting takes $O(n \log n)$; $k$ is the number of chosen coins in the worst case (e.g., all `1`s). |
| **Dynamic Programming** | $O(A \cdot n)$ | $O(A)$ | Outer loop runs $A$ times; inner loop checks $n$ coins; `dp` and `parent` arrays use $O(A)$ space. |
