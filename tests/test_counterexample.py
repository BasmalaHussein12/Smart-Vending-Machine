def greedy_coin_change(coins, amount):
    coins_sorted = sorted(coins, reverse=True)
    used = []
    remaining = amount
    for coin in coins_sorted:
        while remaining >= coin:
            used.append(coin)
            remaining -= coin
    if remaining != 0:
        return None
    return used


def dp_coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    parent = [-1] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
                parent[a] = coin

    if dp[amount] == float("inf"):
        return None

    used = []
    curr = amount
    while curr > 0:
        coin = parent[curr]
        used.append(coin)
        curr -= coin
    used.sort(reverse=True)
    return used


def run_counterexample():
    coins = [1, 3, 4]
    amount = 6

    greedy_res = greedy_coin_change(coins, amount)
    dp_res = dp_coin_change(coins, amount)

    print("Coins:", coins, "| Target Amount:", amount)
    print(f"Greedy -> coins: {greedy_res}, count: {len(greedy_res)}")
    print(f"DP     -> coins: {dp_res}, count: {len(dp_res)}")

    assert len(dp_res) < len(greedy_res), "Expected DP to use fewer coins than Greedy"
    assert len(greedy_res) == 3 and len(dp_res) == 2


if __name__ == "__main__":
    run_counterexample()
    print("Test passed successfully!")
