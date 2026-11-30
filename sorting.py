
def merge_sort(items, key=lambda x: x):
    """Sort items using the merge sort algorithm."""
    if len(items) <= 1:
        return items

    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def bubble_sort(items, key=lambda x: x):
    """Sort items using the bubble sort algorithm."""
    result = items.copy()
    n = len(result)

    for i in range(n):
        for j in range(0, n - i - 1):
            if key(result[j]) > key(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]

    return result


def lower_bound(items, target, key=lambda x: x):
    """Find the first position where the key is not less than target."""
    low = 0
    high = len(items)

    while low < high:
        middle = (low + high) // 2

        if key(items[middle]) < target:
            low = middle + 1
        else:
            high = middle

    return low
