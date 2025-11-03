# =====================================================
# Tester for Maman 13 - "Programming and Data Analysis in Python"
# Author: Automated QA Script
# =====================================================

from mmn13 import (
    is_included,
    count_triples,
    magic_list,
    str_step,
    is_sub_list_non_seq,
    is_sub_list_seq
)


def run_test(func_name, result, expected):
    status = "✅ PASSED" if result == expected else f"❌ FAILED (Got {result}, Expected {expected})"
    print(f"{func_name:<35} → {status}")


def test_is_included():
    print("\n=== Testing is_included() ===")

    lst1 = [(-20, -10), (-9, 0), (2, 4), (12, 12), (14, 17)]
    run_test("Basic inclusion", is_included(lst1, [-9, -8, 3, 12, 14, 15]), True)
    run_test("Partial missing", is_included(lst1, [1, 4, 8, 12]), False)
    run_test("Empty lst2", is_included(lst1, []), True)
    run_test("Empty lst1", is_included([], [1]), False)
    run_test("Single boundary test", is_included(lst1, [-20, 17]), True)


def test_count_triples():
    print("\n=== Testing count_triples() ===")

    lst = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 18, 19, 22]
    run_test("num = 60", count_triples(lst, 60), 3)
    run_test("num = 80", count_triples(lst, 80), 2)
    run_test("num = 20", count_triples(lst, 20), 0)
    run_test("Empty list", count_triples([], 50), 0)
    run_test("Single element", count_triples([10], 10), 0)


def test_magic_list():
    print("\n=== Testing magic_list() ===")

    run_test("[1, 3, 2]", magic_list([1, 3, 2]), True)
    run_test("[1, 2]", magic_list([1, 2]), True)
    run_test("[1, 2, 1, 3, 8, 5]", magic_list([1, 2, 1, 3, 8, 5]), False)
    run_test("[2, 5, 3, 8, 5, 13, 8]", magic_list([2, 5, 3, 8, 5, 13, 8]), True)
    run_test("Empty list", magic_list([]), True)


def test_str_step():
    print("\n=== Testing str_step() ===")

    run_test("adbrcfa, abc", str_step("adbrcfa", "abc"), 2)
    run_test("abcfbagrcxabcd, abc", str_step("abcfbagrcxabcd", "abc"), 1)
    run_test("zdbfbaagrcxacd, abc", str_step("zdbfbaagrcxacd", "abc"), -1)
    run_test("abcdefg, ace", str_step("abcdefg", "ace"), 2)
    run_test("a, abc", str_step("a", "abc"), -1)
    run_test("aaaaaa, aaa", str_step("aaaaaa", "aaa"), 1)


def test_is_sub_list_non_seq():
    print("\n=== Testing is_sub_list_non_seq() ===")

    lst = [5, 2, 8, 1, 3, 4, 10]
    run_test("[4,10]", is_sub_list_non_seq(lst, [4, 10]), True)
    run_test("[2,3,10]", is_sub_list_non_seq(lst, [2, 3, 10]), True)
    run_test("[3,1,10]", is_sub_list_non_seq(lst, [3, 1, 10]), False)
    run_test("[5,8,1,11]", is_sub_list_non_seq(lst, [5, 8, 1, 11]), False)
    run_test("[]", is_sub_list_non_seq(lst, []), True)


def test_is_sub_list_seq():
    print("\n=== Testing is_sub_list_seq() ===")

    lst = [5, 2, 8, 1, 3, 4, 10]
    run_test("[4,10]", is_sub_list_seq(lst, [4, 10]), True)
    run_test("[2,4,10]", is_sub_list_seq(lst, [2, 4, 10]), False)
    run_test("[]", is_sub_list_seq(lst, []), True)
    run_test("[5,2]", is_sub_list_seq(lst, [5, 2]), True)
    run_test("[1,3,5]", is_sub_list_seq(lst, [1, 3, 5]), False)


def main():
    print("\n===== STARTING MAMAN 13 TESTER =====")
    test_is_included()
    test_count_triples()
    test_magic_list()
    test_str_step()
    test_is_sub_list_non_seq()
    test_is_sub_list_seq()
    print("\n===== ALL TESTS FINISHED =====\n")


if __name__ == "__main__":
    main()
