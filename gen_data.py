import random


def gen_date(size: int) -> dict[str, list[int]]:
    sorted_list = list(range(size))
    reverse_sorted_list = sorted_list[::-1]
    mid = size // 2
    partially_sorted_list = sorted_list[:mid] + random.sample(sorted_list[mid:], mid)
    unsorted_list = random.sample(sorted_list, size)

    return {
        'sorted': sorted_list,
        'reverse_sorted': reverse_sorted_list,
        'partially_sorted': partially_sorted_list,
        'unsorted': unsorted_list
    }
