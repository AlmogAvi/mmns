####### question 1 #######

def is_included(lst1, lst2):
    """
    Check if all elements of list2 are included in a tupple list of ranges list1.
    the idea is to go with two pointers on both lists and check if each element in lst2 is within any of the ranges in lst1.
    if we reach the end of lst1 and there are still elements in lst2 that were not found in any range, we return False.
    if we successfully find all elements of lst2 in the ranges of lst1, we return True.
    this function assumes that both lists are not empty and contain valid integers and are sorted.
    
    Args:
        lst1 (list): The tupple list containing ranges.
        lst2 (list): The second list containing elements to check.

    Returns:
        bool: True if all elements of list2 are in list1, False otherwise.

    runtime complexity: O(n + m) where n is the length of lst1 and m is the length of lst2.
    space complexity: O(1) as we are using only a constant amount of extra space.
    """
    i, j = 0, 0  # Pointers for lst1 and lst2

    while j < len(lst2):
        if i >= len(lst1):
            return False  # No more ranges to check, but still elements in lst2

        start, end = lst1[i]
        current = lst2[j]

        if start <= current <= end:
            j += 1  # Current element is within the range, move to next element in lst2
        elif current < start:
            return False  # Current element is less than the start of the range, cannot be included
        else:
            i += 1  # Move to the next range in lst1

    return True  # All elements in lst2 were found in the ranges of lst1


####### question 2 #######

def count_triples(lst, num):

    """
    Count the number of unique triplets in the list that sum to num.
    this function assumes that the input list contains only sorted integers with no duplicates.
    the idea is to use 3 pointers, one for index i, 
    and two pointers left and right to find pairs that sum to (lst[i]*lst[left]*lst[right]=sum == num).
    if sum>num we move the right pointer to the left to decrease the sum,
    if sum<num we move the left pointer to the right to increase the sum,
    
    Args:
        lst (list): The input list of integers.
        num (int): The target sum for the triplets.

    Returns:
        int: The count of unique triplets that sum to num.

    runtime complexity: O(n^2) where n is the length of the list.
    space complexity: O(1) not storing any additional data structures.

    PS: i had this question in an exam in intro to java course 4 years ago, i failed it in the test and there is no
    way ill ever forget the solution.
    """
    n = len(lst)
    unique_triplets = 0

    for i in range(n):
        if num%lst[i] != 0:
            continue  #  not a multiplier of num

        left, right = i + 1, n - 1 # Two pointers
        
        while left < right: # while pointers do not cross
            current_sum = lst[i] * lst[left] * lst[right]
            if current_sum == num: # found a triplet
                unique_triplets += 1
                left += 1
                right -= 1
            elif current_sum < num: # need a larger sum
                left += 1
            else: # need a smaller sum
                right -= 1

    return unique_triplets


####### question 3 #######

def magic_list(lst):


    """
    Recursively checks whether the given list is a 'magic list'.
    A 'magic list' is one in which every element (except the first and last)
    equals the sum of its two neighbors.
    Lists with fewer than 3 elements are automatically considered magic.

    Args:
        lst (list of int): List of integers.

    Returns:
        bool: True if the list is magic, otherwise False.
    
    runtime complexity: O(n) where n is the length of the list.
    space complexity: O(n) due to the recursion stack.
    """

    if len(lst) < 3: 
     # Base case: lists with fewer than 3 elements are magic, stop recursion
        return True

    if lst[1] != lst[0] + lst[2]:  # Check the elements
        return False

    return magic_list(lst[1:])  
     # Recursive call on the sublist excluding the first element

def str_step(st1, st2):
    """
    Recursively finds the minimal constant step size in which st2 appears within st1,
    starting from the first character of st1. Returns -1 if not found.

    Args:
        st1 (str): The main string.
        st2 (str): The target string.

    Returns:
        int: The minimal step size, or -1 if st2 does not appear in st1.
    
    runtime complexity: O(n^2) in the worst case, where n is the length of st1.
    space complexity: O(n) due to the recursion stack.
    """
    # recursively check for each possible step size

    def check(st1, st2, i, j, step):
        """
        Helper function to check if st2 can be formed from st1 with a given step size.
        """
        if j == len(st2):
            return True  # Successfully matched all characters in st2
        
        if i >= len(st1):  # Reached the end of st1 without matching all of st2
                return False
          
        if st1[i] == st2[j]:
            return check(st1, st2, i + step, j + 1, step) # Match found, move both pointers by step size
        
        return False  # No valid step size found


    def is_valid_input(st1, st2):
        if len(st2) == 0 or len(st1) < len(st2) or len(st1) == 0 or st1[0] != st2[0]:
            return False
        return True


    def find_min_step(st1, st2, step, max_step):
        if step > max_step:
            return -1  # No valid step size found

        if check(st1, st2, step, 1, step):
            return step
        else:
            return find_min_step(st1, st2, step + 1, max_step) # Try the next step size


    max_step = (len(st1) - 1) // (len(st2) - 1)  # Maximum possible step size
    return find_min_step(st1, st2, 1, max_step) if is_valid_input(st1, st2) else -1  # Start checking from step size 1

####### question 4 #######

def is_sub_list_non_seq(lst, sub):
    """
    Check if sub is a sublist of lst in the same order but does not have to be contiguous.
    A non-sequential sublist means that the elements of sub appear in lst
    in the same order but not necessarily consecutively.

    Args:
        lst (list): The main list.
        sub (list): The sublist to check.

    Returns:
        bool: True if sub is a non-sequential sublist of lst, False otherwise.

    runtime complexity: O(n) where n is the length of lst.
    space complexity: O(n) due to the recursion stack.
    """
    if not sub:
        return True  # An empty sublist is always a sublist
    if not lst:
        return False  # Non-empty sublist cannot be found in an empty list
    
    if lst[0] == sub[0]:
        return is_sub_list_non_seq(lst[1:], sub[1:])  # Move both pointers
    
    return is_sub_list_non_seq(lst[1:], sub)  # Move pointer in lst only

def is_sub_list_seq(lst, sub):

    """
    Check if sub is a contiguous sublist of lst.
    A sequential sublist means that the elements of sub appear in lst
    in the same order and consecutively.

    Args:
        lst (list): The main list.
        sub (list): The sublist to check.

    Returns:
        bool: True if sub is a contiguous sublist of lst, False otherwise.
    
    runtime complexity: O(n) where n is the length of lst.
    space complexity: O(n) due to the recursion stack.
    """
    if not sub:
        return True  # An empty sublist is always a sublist
    if not lst:
        return False  # Non-empty sublist cannot be found in an empty list

    # Check if the beginning of lst matches sub
    if lst[:len(sub)] == sub:
        return True

    # Recur with the rest of lst
    return is_sub_list_seq(lst[1:], sub)  # Move pointer in lst only

