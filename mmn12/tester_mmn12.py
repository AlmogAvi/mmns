from mmn12 import (
    check_circle,
    count_circles,
    longest_sub_list,
    move_right,
    arrange,
    check_valid_matrix,
    identity_matrix,
    create_sub_matrix,
    max_identity_matrix
)

def print_test(name, expected, got):
    if expected == got:
        print(f"✅ {name} - Passed (Got: {got})")
    else:
        print(f"❌ {name} - Failed (Expected: {expected}, Got: {got})")

# ================================
# Question 1 - check_circle & count_circles
# ================================

print("\n=== Testing check_circle() and count_circles() ===")

lst1 = [1, 2, 0]
print_test("Simple 3-cycle", 1, check_circle(lst1, 0))
print_test("Partial loop start 1", 1, check_circle(lst1, 1))
print_test("Partial loop start 2", 1, check_circle(lst1, 2))

lst2 = [1, 1, 1]
print_test("No circle (1-point back)", 0, check_circle(lst2, 0))

lst3 = [2, 0, 1]
print_test("Disjoint cycles", 1, check_circle(lst3, 0))
print_test("Count all cycles", 3, count_circles(lst1))

lst4 = [0]
print_test("Single element self-loop", 1, check_circle(lst4, 0))

lst5 = [1, 2, 3, 4, 0]
print_test("Long 5-cycle", 1, check_circle(lst5, 0))
print_test("Total circles", 5, count_circles(lst5))


# ================================
# Question 2 - longest_sub_list
# ================================

print("\n=== Testing longest_sub_list() ===")

print_test("Alternating signs", [1, -2, 3, -4, 5], longest_sub_list([1, -2, 3, -4, 5]))
print_test("Single element", [7], longest_sub_list([7]))
print_test("Empty list", [], longest_sub_list([]))
print_test("No opposites", [5], longest_sub_list([5, 6, 7]))
print_test("Starts later", [4, -1, 2, -3, 5], longest_sub_list([4, -1, 2, -3, 5, 6]))
print_test("All negative", [-1], longest_sub_list([-1, -2, -3]))


# ================================
# Question 3 - move_right & arrange
# ================================

print("\n=== Testing move_right() ===")

print_test("Simple move", [3, 1, 2], move_right([1, 2, 3], 0, 2))
print_test("Invalid indices", [1, 2, 3], move_right([1, 2, 3], 2, 0))
print_test("Move end only", [1, 2, 3], move_right([1, 2, 3], 2, 2))

print("\n=== Testing arrange() ===")

lst_a = [3, -1, 2, -4, 5]
arrange(lst_a)
print_test("Negatives first, keep order", [-1, -4, 3, 2, 5], lst_a)

lst_b = [-1, -2, -3]
arrange(lst_b)
print_test("All negatives stay", [-1, -2, -3], lst_b)

lst_c = [1, 2, 3]
arrange(lst_c)
print_test("All positives stay", [1, 2, 3], lst_c)


# ================================
# Question 4 - Matrices
# ================================

print("\n=== Testing check_valid_matrix() ===")

# Valid odd matrix
mat1 = [[1,2,3],[4,5,6],[7,8,9]]
print_test("Valid odd 3x3", True, check_valid_matrix(mat1))

# Even dimensions
mat2 = [[1,2],[3,4]]
print_test("Even 2x2 matrix", False, check_valid_matrix(mat2))

# Non-integer value
try:
    mat3 = [[1, 2, 3], [4, "x", 6], [7, 8, 9]]
    check_valid_matrix(mat3)
    print("❌ Non-integer element - Expected TypeError not raised")
except TypeError:
    print("✅ Non-integer element raises TypeError")

# Unequal row sizes
try:
    mat4 = [[1, 2], [3, 4, 5]]
    check_valid_matrix(mat4)
    print("❌ Unequal rows - Expected IndexError not raised")
except IndexError:
    print("✅ Unequal rows raise IndexError")


print("\n=== Testing identity_matrix() ===")

mat_id = [[1,0,0],[0,1,0],[0,0,1]]
print_test("True identity 3x3", True, identity_matrix(mat_id))

mat_not_id = [[1,0,0],[0,0,0],[0,0,1]]
print_test("Not identity (center=0)", False, identity_matrix(mat_not_id))

mat_wrong = [[1,0],[0,1]]
print_test("Even-sized identity (invalid)", False, identity_matrix(mat_wrong))


print("\n=== Testing create_sub_matrix() ===")

mat_large = [
    [1,0,0,0,0],
    [0,1,0,0,0],
    [0,0,1,0,0],
    [0,0,0,1,0],
    [0,0,0,0,1]
]
expected_sub = [[1,0,0],[0,1,0],[0,0,1]]
print_test("Center 3x3 from 5x5", expected_sub, create_sub_matrix(mat_large, 3))

print_test("Invalid size (even)", 0, create_sub_matrix(mat_large, 4))


print("\n=== Testing max_identity_matrix() ===")

mat_full_id = [[1,0,0],[0,1,0],[0,0,1]]
print_test("Full identity", 3, max_identity_matrix(mat_full_id))

mat_center_id = [
    [9,9,9,9,9],
    [9,1,0,0,9],
    [9,0,1,0,9],
    [9,0,0,1,9],
    [9,9,9,9,9]
]
print_test("Identity 3x3 inside 5x5", 3, max_identity_matrix(mat_center_id))

mat_no_id = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print_test("No identity matrix", 0, max_identity_matrix(mat_no_id))
