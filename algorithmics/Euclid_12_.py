# Return the sum of the decimal digits of a non-negative integer.

def sum_of_digits(number: int) -> int:
    if number <= 0: 
        raise ValueError("Number must not be negative")
    sum = 0    
    while number > 0:
        digit = number % 10
        sum += digit
        number //= 10
    return sum

def sum_of_digits_2(number: int) -> int:
    if number <= 0: 
        raise ValueError("Number must not be negative")
    sum = 0
    number_str = str(number)
    for digit in number_str:
        sum += int(digit)
    return sum

# 375
# 375 % 10 = 5
# sum += 5
# 375 // 10 = 37
# 37 % 10 = 7
# sum += 7
# 37 // 10 = 3
# 3 % 10 = 3
# sum += 3
# 3 // 10 = 0

print(sum_of_digits_2(375))


# Return the integer formed by reversing the decimal digits of a non_negative number

def reversed_sum_of_digits(number: int) -> int:
    if number <= 0: 
        raise ValueError("Number must not be negative")
    reversed_number = 0   
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10
    return reversed_number

# 465 = 4 * 100 + 6 * 10 + 5 * 1 + 0
# 5
# reversed number

def is_palindrom(number: int) -> bool:
    return number == reversed_sum_of_digits(number)

def is_palindrom_2(value: int) -> bool:
    str_value = str(value)
    right = len(str_value) - 1
    left = 0

    while left < right:
        if str_value[left] != str_value[right]:
            return False
        right -= 1
        left += 1
    return True

def HCF(number_1: int, number_2: int) -> int:
    hcf = 1
    for number in range(1, min(number_1, number_2) + 1):
        if number_1 % number == 0 and number_2 % number == 0:
            hcf = number
    return hcf

def HCF_downward(a: int, b: int) -> int:
    for number in range(min(a, b), 0, -1):
        if a % number == 0 and b % number == 0:
            return number
    return 1

print(reversed_sum_of_digits(465))

# 18, 12
# 18 = 6 + 6 + 6
# 12 = 6 + 6

def HCF_Euclid(a: int, b: int) -> int:
    remainder = 0
    
    while b != 0:
        remainder = a % b
        a = b
        b = remainder
    return a 


# a = 48, b = 18
# 48 % 18 = 12
# a = 18, b = 12
# 18 % 12 = 6
# 12 % 6 = 0

print(HCF_Euclid(48, 18))

# Return the arithmatic mean of values greater to or equal to a threshold.

def arithmatic_mean_to_treshold(values: list[int], treshold: int) -> float | None:
    sum  = 0
    count = 0
    for value in values:
        if value >= treshold:
            sum += value 
            count += 1
    if count == 0:
        return None
    return sum / count

