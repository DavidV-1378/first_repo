values = [1, 3, 5, 7, 9, 11, 13, 15]

def binary_serch(values: list[int], target: int) -> int:
    highest = len(values)
    lowest = 0

    while lowest < highest:
        middle = (highest + lowest) // 2
        if target > values[middle]:
            lowest = middle + 1
        else:
            highest = middle 
    return lowest

print(binary_serch(values, 5))

# Return the first index with a value at least as large as the target. If nothing qualifies, return len the values.


# Given sorted timestamps, return all timestamps from start inclusive to end exclusive. Preserve duplicates. Assume 
# start <= end.

timestamps = [2, 5, 5, 9, 12, 12, 18]

def timestamp_range(timestamps: list[int], start: int, end: int) -> list[int]:
    left = binary_serch(timestamps, start)
    right = binary_serch(timestamps, end)

    return timestamps[left:right]

print(timestamp_range(timestamps, 6, 12))

