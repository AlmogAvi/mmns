######question 1######

def calc(num1, oper, num2):
    """Performs basic arithmetic operations.
    בדף המטלה מצוין כי הפונקציה מקבלת שני מספרים ופעולה עליהן אך שם הפונקציה
      במטלה מכיל רק את שני המשתנים ללא הפעולה לכן אינני יודע אם תשובה זו תעבור
        את הטסטר המובנה אך כך אני הבנתי את השאלה
    Args:
        num1 (int): The first number.
        num2 (int): The second number.
        op (str): The operation to perform ('+', '-', '*', '/').
        Returns:
            int or float: The result of the arithmetic operation."""
    if oper == '+':
        return num1 + num2
    elif oper == '-':
        return num1 - num2
    elif oper == '*':
        return num1 * num2
    elif oper == '/':
        return None if num2 == 0 else num1 / num2
    #not much to explain here


def print_calc(num1, num2, op):
    """Prints the results of various arithmetic operations between two numbers."""
    result = calc(num1, num2, op)
    if result is None:
        print("Can't divide by zero")
        return;
    print(f"{num1} {op} {num2} = {result}")
    

def valid_op(op):
    """Checks if the provided operation is valid.
    Args:
        op (str): The operation to check.
    Returns:
        bool: True if the operation is valid, False otherwise.
    """
    return op in ['+', '-', '*', '/']


def compute_calcs(n):
    """
    does n arithmetic calculations based on input from user.

    Parameters:
        n (int): The number of calculations to do.

    Behavior:
        For each calculation, the user enters two integers
        and an arithmetic operation ('+', '-', '*', '/').
        The function prints the expression and its result.
        If divisided by zero, prints "Can't divide by zero". 
        """
    for _ in range(n):
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /): ")
        if not valid_op(op): # the assingnment specified not to check the numbers but not the operation
            print("Invalid operation. Please try again.")
            continue
        print_calc(num1, num2, op)


######question 2######

def is_armstrong_number(num):
    """Checks if a number is an Armstrong number.
    An Armstrong number is a number that is equal to the sum of its own digits
    each raised to the power of the number of digits.
    there is a more mathematical way to do this by understanding the properties of armstrong numbers
    realising that there is a limit to how big they can be
    therefore a finite amount which we can store and use in a hashset for O(1) lookup time
    but this is the more general approach
    
    Args:
        num (int): The number to check.
    """
    if num <= 0:
        return False
    num_str = str(num)
    num_digits = len(num_str)
    sum_of_powers = sum(int(digit) ** num_digits for digit in num_str)
    return sum_of_powers == num
#An Armstrong number is a number that is equal to the sum of its own digits each raised to the power of the number of digits.


def count_armstrong_numbers():
    """prints all the Armstrong numbers from 1 to 10000.
    """
    for num in range(1, 10001):
        if is_armstrong_number(num):
            print(num)


######question 3######

def decompressed(compressed):
    """Decompresses a run-length encoded string.
    
    Args:
        compressed (str): The compressed string in the format 'a2bc3e5dab'.
    
    Returns:
        str: The decompressed string.
    """
    decompressed_str = ""
    i = 0
    while i < len(compressed):
        char = compressed[i]
        i += 1
        count_str = ""
        while i < len(compressed) and compressed[i].isdigit():# check for digits
            count_str += compressed[i]
            i += 1
        count = int(count_str) if count_str else 1 # default to 1 if no digits found
        for j in range(count):
            decompressed_str += char # repeat the character 'count' times
   #end while
    return decompressed_str
#The function reads each character and its following digits if there are any to determine how many times to repeat the character.


######question 4######

def count_sub(s,sub):
    """Counts the occurrences of a substring within a string.
    
    Args:
        s (str): The main string.
        sub (str): The substring to count.
    
    Returns:
        int: The number of occurrences of the substring in the main string.
    """
    if (len(sub) == 0 or len(s) == 0) or (len(sub) > len(s)): #edge cases
        return 0
    count = 0
    sub_len = len(sub) #avoiding repeated len() calls
    for i in range(len(s) - sub_len + 1):
        if s[i:i + sub_len] == sub: # check for substring match using slicing
            count += 1
    return count