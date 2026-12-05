from collections import deque
import random

# H1)

def best_block(values: list[int], size: int) -> tuple[int, int]:
    if size <= 0 or size > len(values):
        raise ValueError("Invalid size")

    current = 0
    for index in range(size):
        current += values[index]

    max_sum = current
    best_start = 0

    for right in range(size, len(values)):
        entering = values[right]
        start_index = right - size + 1
        leaving = values[start_index - 1]

        current -= leaving
        current += entering

        if current >= max_sum:
            max_sum = current
            best_start = start_index

    return (best_start, max_sum)

# H2)

def frequency_report(values: list[str]) -> list[tuple[str, int]]:
    if not values:
        return []

    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1

    results = sorted(counts.items(), key = lambda item: item[1], reverse = True)

    return results

# H3)

def served_requests(events: list[tuple[str, str]]) -> list[str]:
    waiting_queue = deque()
    active_ids = set()
    served_list = []

    for action, req_id in events:
        if action == "add":
            waiting_queue.append(req_id)
            active_ids.add(req_id)

        elif action == 'cancel':
            active_ids.discard(req_id)

        elif action == "serve":
            while waiting_queue and waiting_queue[0] not in active_ids:
                waiting_queue.popleft()

            if waiting_queue:
                serve_id = waiting_queue.popleft()
                active_ids.remove(serve_id)
                served_list.append(serve_id)
    
    return served_list

# H4)

def selection_sort(elements: list[int]) -> None:
    n = len(elements)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if elements[j] < elements[min_index]:
                min_index = j
        elements[i], elements[min_index] = elements[min_index], elements[i]


def sorted_copy(values: list[int]) -> list[int]:
    results = list(values)
    selection_sort(results)
    return results

# H5)

# H2.1

def lenght_run(values: list[int], threshold: int) -> int:
    if not values:
        return 0
    count = 0
    longest_lenght = 0
    for value in values:
        if value >= threshold:
            count += 1
            longest_lenght = max(count, longest_lenght)
        else:
            count = 0
    return longest_lenght


def range_totals(values: list[int], queries: list[tuple[int, int]]) -> list[int]:
    running_total = [0]
    totals = []
    for value in values:
        running_total.append(value + running_total[-1])
    for start, end in queries:
        if not 0 <= start <= end <= len(values):
            raise ValueError("Invalid range")
        totals.append(running_total[end] - running_total[start])
    return totals

