# tester_mmn11.py
# -------------------------------------------------
# Detailed tester for MMN 11
# -------------------------------------------------

from mmn11 import calc, compute_calcs, is_armstrong_number, count_armstrong_numbers, decompressed, count_sub


def assert_equal(name, got, expected):
    """Utility to show PASS/FAIL results clearly."""
    if got == expected:
        print(f"✅ {name} - Passed (Got: {got})")
    else:
        print(f"❌ {name} - Failed (Got: {got}, Expected: {expected})")


# -------------------------------------------------
# Question 1A - calc()
# -------------------------------------------------
def test_calc():
    print("\n=== Testing calc() ===")

    # Basic operations
    assert_equal("10 + 5", calc(10, 5, '+'), 15)
    assert_equal("10 - 5", calc(10, 5, '-'), 5)
    assert_equal("10 * 5", calc(10, 5, '*'), 50)
    assert_equal("10 / 5", calc(10, 5, '/'), 2.0)

    # Division by zero
    assert_equal("10 / 0", calc(10, 0, '/'), None)

    # Negative numbers
    assert_equal("-5 * 3", calc(-5, 3, '*'), -15)
    assert_equal("-10 + 10", calc(-10, 10, '+'), 0)
    assert_equal("-10 - 10", calc(-10, 10, '-'), -20)
    assert_equal("-10 / 2", calc(-10, 2, '/'), -5)

    # Zero operations
    assert_equal("0 + 5", calc(0, 5, '+'), 5)
    assert_equal("5 - 0", calc(5, 0, '-'), 5)
    assert_equal("0 * 5", calc(0, 5, '*'), 0)

    # Invalid operator
    assert_equal("10 ^ 3", calc(10, 3, '^'), None)


# -------------------------------------------------
# Question 1B - compute_calcs()
# -------------------------------------------------
def test_compute_calcs():
    print("\n=== Testing compute_calcs() ===")
    print("Manual test only (interactive input).")
    print("Example input sequence:")
    print("10\n5\n+\n")
    print("10\n0\n/\n")
    print("4\n2\n*\n")
    print("Expected output:")
    print("10 + 5 = 15\nCan't divide by zero\n4 * 2 = 8\n")
    # Uncomment below if you want to test manually:
    # compute_calcs(3)


# -------------------------------------------------
# Question 2A - is_armstrong_number()
# -------------------------------------------------
def test_is_armstrong():
    print("\n=== Testing is_armstrong_number() ===")
    true_cases = [1, 2, 3, 153, 370, 371, 407, 1634, 8208, 9474]
    false_cases = [0, 10, 100, 200, 500, 999, 4321, -153]

    for n in true_cases:
        assert_equal(f"{n} (True case)", is_armstrong_number(n), True)
    for n in false_cases:
        assert_equal(f"{n} (False case)", is_armstrong_number(n), False)


# -------------------------------------------------
# Question 2B - count_armstrong_numbers()
# -------------------------------------------------
def test_count_armstrong_numbers():
    print("\n=== Testing count_armstrong_numbers() ===")
    print("Expected Armstrong numbers from 1–10000:")
    print("[1–9, 153, 370, 371, 407, 1634, 8208, 9474]")
    print("Your function output:")
    count_armstrong_numbers()
    print("If it printed all the numbers above, ✅ Passed.")
    print()


# -------------------------------------------------
# Question 3 - decompressed()
# -------------------------------------------------
def test_decompressed():
    print("\n=== Testing decompressed() ===")
    assert_equal("a2bc3e5dab", decompressed("a2bc3e5dab"), "aabccceeeeedab")
    assert_equal("abcde", decompressed("abcde"), "abcde")
    assert_equal("x5", decompressed("x5"), "xxxxx")
    assert_equal("a1b1c1", decompressed("a1b1c1"), "abc")
    assert_equal("z10", decompressed("z10"), "zzzzzzzzzz")

    # Edge cases
    assert_equal("Empty string", decompressed(""), "")
    assert_equal("Single char", decompressed("a"), "a")


# -------------------------------------------------
# Question 4 - count_sub()
# -------------------------------------------------
def test_count_sub():
    print("\n=== Testing count_sub() ===")
    assert_equal("ababa, aba", count_sub("ababa", "aba"), 2)
    assert_equal("aaaaa, aa", count_sub("aaaaa", "aa"), 4)
    assert_equal("aba, abab", count_sub("aba", "abab"), 0)
    assert_equal("abcabcabc, abc", count_sub("abcabcabc", "abc"), 3)

    # Edge cases
    assert_equal("empty sub", count_sub("abc", ""), 0)
    assert_equal("empty string", count_sub("", "a"), 0)
    assert_equal("sub longer than s", count_sub("ab", "abcd"), 0)
    assert_equal("identical strings", count_sub("aaa", "aaa"), 1)
    assert_equal("overlapping", count_sub("aaaa", "aa"), 3)
    assert_equal("no match", count_sub("abcdef", "gh"), 0)


# -------------------------------------------------
# Run all tests
# -------------------------------------------------
if __name__ == "__main__":
    test_calc()
    test_compute_calcs()
    test_is_armstrong()
    test_count_armstrong_numbers()
    test_decompressed()
    test_count_sub()
    print("\n✅ Testing completed.")
