from Euclid_12_ import HCF_Euclid

# LCM

def LCM(a: int, b: int) -> int | None:
    results_a: list[int] = []
    results_b: list[int]= []
    left_a = 0
    left_b = 0
    for number in range(1, max(a, b) + 1): 
        results_a.append(a * number)
        results_b.append(b * number)
    while left_a <= len(results_a) and left_b <= len(results_b):
        value_a = results_a[left_a]
        value_b = results_b[left_b]
        if value_a == value_b:
            return value_a
        elif value_a < value_b:
            left_a += 1
        else:
            left_b += 1
    return None

print(LCM(4, 9))

# 4, 6
# 4: [4, 8, 12, 16, 20, 24]
# 6: [6, 12, 18, 24]


def LCM_no_list(a: int, b: int) -> int:
    current_a = a
    current_b = b
    while current_a != current_b:
        if current_a < current_b:
            current_a += a
        else:
            current_b += b
    return current_a

# 4, 6
# 4:
# 6:

def LCM_division(a: int, b: int) -> int:
    step = max(a, b)
    minimum = min(a, b)
    comapre = step
    while comapre % minimum != 0:
        comapre += step
    return comapre

print(LCM_division(4, 6))

def LCM_euclid(a: int, b:int) -> int:
    hcf: int = HCF_Euclid(a, b)
    return (a // hcf) * b

print(LCM_division(89, 97))