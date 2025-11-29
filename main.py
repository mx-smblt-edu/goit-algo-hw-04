from timeit import timeit

import rich
from rich.table import Table

from gen_data import gen_date
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from timsort import timsort


def sort(origin: list[int]):
    list_for_insertion_sort = origin.copy()
    list_for_merge_sort = origin.copy()
    list_for_timsort = origin.copy()

    insertion_sort_time = timeit(lambda: insertion_sort(list_for_insertion_sort), number=1)
    merge_sort_time = timeit(lambda: merge_sort(list_for_merge_sort), number=1)
    timsort_time = timeit(lambda: timsort(list_for_timsort), number=1)

    # ms
    return (
        str(round(insertion_sort_time * 1000, 5)),
        str(round(merge_sort_time * 1000, 5)),
        str(round(timsort_time * 1000, 5))
    )


def main():
    table = Table(min_width=100, show_header=True, width=100)
    table.add_column("List size", justify="right", no_wrap=True)
    table.add_column("List type", justify="left", no_wrap=True)
    table.add_column("Insertion sort (ms)", justify="right", no_wrap=True)
    table.add_column("Merge sort (ms)", justify="right", no_wrap=True)
    table.add_column("Timsort (ms)", justify="right", no_wrap=True)

    list_sizes = [100, 500, 1000, 5000, 10_000]
    for size in list_sizes:
        for key, lst in gen_date(size).items():
            insertion_sort_time, merge_sort_time, timsort_time = sort(lst)
            table.add_row(str(size), key, insertion_sort_time, merge_sort_time, timsort_time)
        table.add_section()
    rich.print(table)


if __name__ == "__main__":
    main()
