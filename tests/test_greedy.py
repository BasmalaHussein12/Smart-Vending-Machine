def test_greedy():
    # (amount, expected number of coins; None = impossible)
    tests = [
        (0, 0),       # edge case: no change needed
        (25, 1),      # exactly one coin
        (50, 1),
        (175, 3),     # 100 + 50 + 25
        (600, 2),     # 500 + 100
        (2500, 2),    # 2000 + 500
        (3075, 4),    # 2000 + 1000 + 50 + 25
        (6000, 3),    # 2000 x 3 (same coin repeated)
        (10, None),   # impossible: smaller than the smallest coin
        (30, None),   # impossible: 25 + 5 left over
        (110, None),  # impossible: 100 + 10 left over
    ]

    for amount, expected in tests:
        count, used = greedy_change(amount)
        # Check the count AND that the coins really add up to the amount
        ok = (count == expected) and (count is None or sum(used) == amount)
        print(f"{'PASS' if ok else 'FAIL'}  amount={amount:5d} -> count={count}, coins={used}")
        assert ok

    # Negative amount must be rejected
    try:
        greedy_change(-5)
        raise AssertionError("negative amount should raise an error")
    except ValueError:
        print("PASS  negative amount rejected")

    # Quick look at why greedy is not always optimal (Student 3 explains it in detail)
    count, used = greedy_change(6, [1, 3, 4])
    print(f"\nCoins {{1,3,4}}, amount 6 -> greedy gives {count} coins {used}, "
          f"optimal is 2 coins [3, 3]")

    # Bonus: limited stock
    assert greedy_change_limited(150, [25, 50, 100], [2, 1, 1]) == (2, [100, 50])
    assert greedy_change_limited(75, [50, 100], [1, 1]) == (None, [])
    # Duplicate coin types still work: [50, 50] with stock [1, 1] = two 50-coins
    assert greedy_change_limited(100, [50, 50], [1, 1]) == (2, [50, 50])
    # A coin value of 0 is rejected (no ZeroDivisionError)
    try:
        greedy_change_limited(100, [0, 50], [1, 1])
        raise AssertionError("coin 0 should raise an error")
    except ValueError:
        pass
    print("PASS  limited stock")


if __name__ == "__main__":
    test_greedy()
