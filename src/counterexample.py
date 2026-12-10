def greedy_change(coins, amount):
    coins_sorted = sorted(coins, reverse=True)
    chosen = []
    rem = amount
    for c in coins_sorted:
        while rem >= c:
            chosen.append(c)
            rem -= c
    return chosen if rem == 0 else None


def dp_change(coins, amount):
    INF = float("inf")
    dp = [INF] * (amount + 1)
    parent = [-1] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        for c in coins:
            if c <= s and dp[s - c] + 1 < dp[s]:
                dp[s] = dp[s - c] + 1
                parent[s] = c

    if dp[amount] == INF:
        return None

    chosen = []
    curr = amount
    while curr > 0:
        c = parent[curr]
        chosen.append(c)
        curr -= c
    chosen.sort(reverse=True)
    return chosen


def demonstrate_counterexample():
    coins = [1, 3, 4]
    amount = 6

    greedy_sol = greedy_change(coins, amount)
    dp_sol = dp_change(coins, amount)

    print("=== Coin Change Counterexample ===")
    print(f"Coins set : {coins}")
    print(f"Target    : {amount}\n")

    print(f"Greedy result : {greedy_sol} -> {len(greedy_sol)} coins")
    print(f"DP result     : {dp_sol} -> {len(dp_sol)} coins\n")

    print("Why Greedy fails:")
    print(
        "- Greedy picks the largest coin first (4), leaving 2, which forces two 1s -> [4, 1, 1] (3 coins)."
    )
    print("Why DP succeeds:")
    print(
        "- DP evaluates subproblems from 0 to 6 and finds that two 3s -> [3, 3] (2 coins) is optimal."
    )


if __name__ == "__main__":
    demonstrate_counterexample()
