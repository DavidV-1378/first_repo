"""def b():
    print("inside b")

def a():
    print("start a")
    b()
    print("end a")

a()"""

"""def b(x):
    x = x - 1
    print(x)

def a(x):
    b(x)
    print(x)

a(5)"""

"""def hello():
    while True:
        print(hello)

hello()"""

# Recursive countdown

"""def countdown(n: int):
    if n == 0:
        return
    print(n)
    countdown(n - 1)
    print(n)

countdown(5)"""

"""def ascending(n: int):
    if n == 0:
        return
    ascending(n - 1)
    print(n)

ascending(10)"""

"""def sum_numbers(n: int):
    if n == 0:
        return 0
    smaller_sum = sum_numbers(n - 1)
    result = n + smaller_sum
    return result
    # return sum_numbers(n - 1) + n


print(sum_numbers(5))"""

"""def f():
    print(5)

x = f()

print(x)

def f2():
    return 5

x = f2()

print(x)"""

"""def factorial(n: int):
    if n == 0:
        return 1
    return factorial(n - 1) * n

print(factorial(5))"""

# Write a recursive function that prints the even natural numbers from 2 to n. Ascending.

"""def even_numbers_ascending(n: int):
    if n == 1:
        return
    even_numbers_ascending(n - 1)
    if n % 2 == 0:
        print(n)

even_numbers_ascending(10)"""

# Calcualte a ^ 5 recursively. Where n is a non-negative integer.

"""def power(a: int, n: int):
    if n == 0:
        return 1
    return power(a, n - 1) * a


print(power(2, 5))"""

# Calculate the sum of the digits of a non-negative integer.

"""def sum_digits(n: int):
    if n == 0:
        return 0 
    return sum_digits(n // 10) + n % 10

print(sum_digits(5283))"""

# Count of digits of a number.

"""def digits(n: int):
    if n < 10:
        return 1
    return digits(n // 10) + 1


print(digits(5283))"""

#TO-DO:
    # 1) Print the digits of a number in original order. 
    # 2) Sum the elements in a list.
    # 3) Find the max element of a list.
    # 4) Find the greatest common devisor with Euclid.

# 1)
"""def digits_in_order(n: int):
    if n == 0:
        return 
    digits_in_order(n // 10)
    n = n % 10
    print(n)

digits_in_order(5283)"""

# 2) 
def sum_list(values: list):
    if len(values) == 0:
        return 0
    return sum_list(values[1:])
    



