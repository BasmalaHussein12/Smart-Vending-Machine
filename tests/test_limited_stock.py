
from dp import dp_change_limited


def test_limited_stock():

    # Normal limited stock test
    count, used = dp_change_limited(
        150, [25, 50, 100], [2, 1, 1]
    )

    assert count == 2
    assert used == [100, 50]

    print("PASS Limited stock normal case")

    # Impossible change
    count, used = dp_change_limited(
        75, [50, 100], [1, 1]
    )

    assert count is None
    assert used == []

    print("PASS Impossible change")

    # Duplicate coin types
    count, used = dp_change_limited(
        100, [50, 50], [1, 1]
    )

    assert count == 2
    assert used == [50, 50]

    print("PASS Duplicate coin types")

    # No coins available
    count, used = dp_change_limited(
        50, [50, 100], [0, 0]
    )

    assert count is None
    assert used == []

    print("PASS Empty stock")

    # Limited stock must not be exceeded
    count, used = dp_change_limited(
        200, [100], [1]
    )

    assert count is None
    assert used == []

    print("PASS Stock limit respected")

    # Zero amount
    count, used = dp_change_limited(
        0, [25, 50], [2, 2]
    )

    assert count == 0
    assert used == []

    print("PASS Zero amount")

    # Invalid coin
    try:
        dp_change_limited(100, [0, 50], [1, 1])
        raise AssertionError("Coin 0 should raise an error")

    except ValueError:
        print("PASS Invalid coin rejected")

    # Negative amount
    try:
        dp_change_limited(-5, [25, 50], [2, 2])
        raise AssertionError("Negative amount should raise an error")

    except ValueError:
        print("PASS Negative amount rejected")

    # Invalid stock length
    try:
        dp_change_limited(100, [25, 50], [1])
        raise AssertionError("Invalid stock should raise an error")

    except ValueError:
        print("PASS Invalid stock rejected")

    print("\nAll limited stock tests passed!")


if __name__ == "__main__":
    test_limited_stock()
