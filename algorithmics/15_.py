# Given a list of integers, return start index and lenght for its longest contigous strictly increasing streak. On equal lenghts, return the
# earliest start. Return None for empty list. One item is a streak of lenght one, equal adjecent values break a streak.

list_nums = [5, 1, 2, 4, 3, 7, 8]

def contigious_streak(values: list[int]) -> tuple[int, int] | None:
    if not values:
        return None

    best_start_index = 0
    longest_length = 1

    
    for i in range(len(values)):
        print(i)
        end = i
        while end + 1 < len(values) and values[end] < values[end + 1] :
            end += 1
        lenght = end - i + 1
        if lenght > longest_length:
            longest_length = lenght
            best_start_index = i
    return best_start_index, longest_length

print(contigious_streak([4, 7, 3, 9, 1, 2, 3, 5]))

# TODO optimise

# Input is an integer, n >= 0, and a list containing exactly n distinct integers from [0, n]. Exactly one value from the range is missing.
# Return it. Input order is arbitrary, preserve the list. 

n = 5
values = [3, 0, 5, 1, 4]

def missing_number(values: list[int], n: int) -> int:
    set_values = set(values)

    count = 0
    while count < n + 1:
        if count not in set_values:
            return count
        count += 1
    raise ValueError("No such value")

def missing_number_by_sum(values: list[int], n: int) -> int:
    except_sum_values = (n * (n + 1)) // 2
    sum_values = sum(values)
    return except_sum_values - sum_values

print(missing_number_by_sum(values, n))