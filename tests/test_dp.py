
from dp import dp_change


def test_dp():

    tests = [
        (0, 0),
        (25, 1),
        (50, 1),
        (175, 3),
        (600, 2),
        (2500, 2),
        (3075, 4),
        (6000, 3),
        (10, None),
        (30, None),
        (110, None),
    ]

    for amount, expected in tests:

        count, used = dp_change(amount)

        ok = (
            count == expected
            and (count is None or sum(used) == amount)
        )

        print(
            f"{'PASS' if ok else 'FAIL'} "
            f"amount={amount:5d} -> count={count}, coins={used}"
        )

        assert ok

    # ---- Counterexample test ----
    count, used = dp_change(6, [1, 3, 4])

    assert count == 2
    assert sum(used) == 6

    print(
        f"PASS Counterexample: "
        f"amount=6 -> count={count}, coins={used}"
    )

    # ---- Negative amount ----
    try:
        dp_change(-5)
        raise AssertionError("Negative amount should raise an error")

    except ValueError:
        print("PASS Negative amount rejected")

    # ---- Invalid coin ----
    try:
        dp_change(100, [0, 50])
        raise AssertionError("Coin 0 should raise an error")

    except ValueError:
        print("PASS Invalid coin rejected")


if __name__ == "__main__":
    test_dp()
