# merge sort divides the list into smaller sections sorts them and merges them back together. Time complexity: O(n log n)
def merge_sort(items, key=lambda x: x):
    """Sort items using the merge sort algorithm."""
    if len(items) <= 1:
        return items

# finds the middle position so the list can be divided into two halves
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)

    result = []
    i = 0
    j = 0

# compares the first remaining item in each half and adds the smaller one to the sorted result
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

# bubble sort repeatedly compares neighbouring items and swaps them when they are in the wrong order . Time complexity: O(n²)
def bubble_sort(items, key=lambda x: x):
    """Sort items using the bubble sort algorithm."""
# creates a copy so the original list is not changed by the sorting process
    result = items.copy()
    n = len(result)

    for i in range(n):
        for j in range(0, n - i - 1):
            if key(result[j]) > key(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]

    return result

# binary Search finds the first position where an items key is greater than or equal to the target. Time complexity: O(log n)
def lower_bound(items, target, key=lambda x: x):
    """Find the first position where the key is not less than target."""
    low = 0
    high = len(items)

    while low < high:
        middle = (low + high) // 2

# if the middle item is smaller than the target the search continues in the right half. Otherwise it continues in the left half
        if key(items[middle]) < target:
            low = middle + 1
        else:
            high = middle

    return low
