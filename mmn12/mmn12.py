######question 1#######

def check_circle(lst,start):
    """checks if the there is a circle in the index.

    Args:
        lst (list of int): The list of non-negative integers.
        start (int): The index to check.

    Returns:
            1 if there is a circle in the digit, 0 otherwise."""

    digit = lst[start]
    len_lst = len(lst)
    counter = 0 # to avoid infinite loop
    while counter < len_lst: # a circle can be at most the length of the list
        counter += 1
        digit = lst[digit]
        if digit == start:
            return 1
    return 0


def count_circles(lst):
    """Counts the total number of circles in the digits of the given list 
       using check_circle.
    
    Args:
        list (list of int): The list of non-negative integers.
    """
    total_circles = 0
    for num in range(len(lst)):
        total_circles += check_circle(lst,num)
    return total_circles


#####question 2######


def longest_sub_list(lst):
    """Finds the length of the longest sub-list of consecutive 
       opposite elements.
    
    Args:
        lst (list): The input list.

    Returns: the longest sublist
        """
    if not lst:
        return []
    
    curr = [lst[0]]
    longest  = [lst[0]] # initialize longest with first element
    
    for i in range(1, len(lst)):
        if lst[i] * lst[i-1] < 0: # check if opposite sign
            curr.append(lst[i])
        else:# break the chain
            if len(curr) > len(longest): # update longest
                longest = curr.copy()
            curr = [lst[i]]

    if len(curr) > len(longest): # final check
        longest = curr.copy()

    return longest


######question 3######


def move_right(lst,start,end):
    """
    Moves all nums in the list from start to end one spot to the right, preserving the order of elements.

    Args:
        lst (list of int): The input list of integers.
        start (int): The starting index.
        end (int): The ending index.

    Returns:
        list of int: The modified list.
    """
    if start < 0 or end >= len(lst) or start > end:
        return lst  # Invalid indices, return the list as is

    temp = lst[end] # store the value at end index

    while end > start:
        lst[end] = lst[end - 1] # shift all right
        end -= 1

    lst[start] = temp # place the stored value at start index

    return lst


def arrange(lst):
    """
    Arranges the list so that all negative numbers come before postivie numbers,
    keeping their original relative order.
    
    Args:
        lst (list of int): The input list of integers.
    
    Returns:
        list of int: The arranged list with negative first, then positive.
    """
    negative_count = 0
    for i in range(len(lst)):
        if lst[i] < 0: # Move all negative numbers to the front
            move_right(lst, negative_count, i)
            negative_count += 1
    

######question 4######


def check_valid_matrix(mat):
    """checks if the given matrix is valid (all rows have the same number of columns and all elements are integers).
    
    Args:
        mat (list of list of int): The input matrix.
    Returns:
        bool: True if the matrix is valid, False otherwise.
    """
    if not isinstance(mat, list) or not all(isinstance(row, list) for row in mat):
        # Not a matrix
        return False

    if len(mat) == 0 or len(mat[0]) == 0 or len(mat) != len(mat[0]):
            return False  # not an identity matrix.
    
    num_rows = len(mat)
    num_cols = len(mat[0]) # initialize
    

    for row in mat: # check each row and column for validity
        if len(row) != num_cols:
            raise IndexError
        for elem in row:
            if not isinstance(elem, int):
                raise TypeError
            
    if(num_rows%2==0 or num_cols%2==0):
        return False

    return True


def identity_matrix(mat):
    """
    checks if the given matrix is an identity matrix.
    
    Args:
        mat (list of list of int): The input matrix.

    Returns:
        bool: True if the matrix is an identity matrix, False otherwise.
    """
    try:
        if not check_valid_matrix(mat):
            return False
        
        n = len(mat)
        
        for i in range(n):
            for j in range(n):
                # Check identity matrix conditions
                if i == j and mat[i][j] != 1:
                    return False
                elif i != j and mat[i][j] != 0:
                    return False
                
        return True
    
    except IndexError:
        print("Not all rows size are equal")
        return 0

    except TypeError:
        print("Not all values are integer")
        return 0
            

def create_sub_matrix(mat,size):
    """
    Creates a sub-matrix of the given odd size from the center of the input matrix.
        the function assumes the input has odd dimensions.
        
        Args:
            mat (list of list of int): The input matrix.
            size (int): The size of the sub-matrix to create.

        Returns:
            x.
        """
    try:
        
        if not check_valid_matrix(mat):
                return 0
        
        start = len(mat) // 2 - size // 2
        end = start + size

        # Extract the sub-matrix from the center
        return [row[start:end] for row in mat[start:end]]

    except IndexError:
        print("Not all rows size are equal")
        return 0

    except TypeError:
        print("Not all values are integer")
        return 0
    
    
def max_identity_matrix(mat):
    """
    Finds the largest identity sub-matrix within the given matrix from the center if the matrix is valid.

    Args:
        mat (list of list of int): The input matrix.
    Returns:
        int: The size of the largest identity sub-matrix.
    """
    try: 
        
        if not check_valid_matrix(mat):
            return 0

        max_size = len(mat) # maximum odd size

        while max_size >= 1: # check all odd sizes down to 1
            sub_mat = create_sub_matrix(mat, max_size)
            if identity_matrix(sub_mat):
                return max_size
             # found the largest identity matrix using previous functions
            max_size -= 2 # decrease by 2 to keep it odd

        return 0
    
    except IndexError:
        print("Not all rows size are equal")
        return 0

    except TypeError:
        print("Not all values are integer")
        return 0