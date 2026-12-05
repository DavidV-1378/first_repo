# 48 = 2 * 24 = 3 * 16 = 4 * 12 = 6 * 8 
# 36 = 2 * 18 = 3 * 12 = 4 * 9 = 6 * 6 

def is_prime(number: int) -> bool:
    if number < 2:
        return False
    for value in range(number - 1, 2, -1):
        if number % value == 0:
            return False
    return True

def is_prime_sqrt(number: int) -> bool:
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    d = 3
    while d * d <= number:
        if number % d == 0:
            return False
        d += 2
    return True

# For a positive integer, return every positive divisor ascending.

def positive_divisor_ascending(number: int) -> list[int]:
    d = 1
    divisors = []
    partners = []
    while d * d <= number:
        if number % d == 0:
            divisors.append(d)
            if number // d != d:
                partners.append(number // d)
        d += 1    
    partners.reverse()
    return divisors + partners

print(positive_divisor_ascending(36))