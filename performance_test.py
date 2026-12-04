
import random
import time

from sorting import merge_sort, bubble_sort


def measure_time(sort_function, data, repeats=3):
    """Measure the average time taken by a sorting algorithm."""
    times = []

    for _ in range(repeats):
        start = time.perf_counter()
        sort_function(data)
        end = time.perf_counter()

        times.append(end - start)

    return sum(times) / repeats


def run_comparison():
    """Compare Merge Sort and Bubble Sort with different data sizes."""

    sizes = [100, 500, 1000, 2000, 4000]

    print("\nSORTING ALGORITHM PERFORMANCE COMPARISON")
    print("-" * 65)
    print(f"{'Data size':<12}{'Merge Sort (s)':<22}{'Bubble Sort (s)':<20}")
    print("-" * 65)

    for size in sizes:
        data = [random.randint(1, 100000) for _ in range(size)]

        merge_time = measure_time(merge_sort, data)
        bubble_time = measure_time(bubble_sort, data)

        print(f"{size:<12}{merge_time:<22.6f}{bubble_time:<20.6f}")

    print("-" * 65)


if __name__ == "__main__":
    run_comparison()
