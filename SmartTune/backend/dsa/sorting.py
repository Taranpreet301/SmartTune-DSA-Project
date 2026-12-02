def merge_sort(items, key=lambda x: x):
    """Return a sorted copy using merge sort; O(n log n) time, O(n) extra space."""
    values = list(items)
    if len(values) <= 1:
        return values
    mid = len(values) // 2
    left, right = merge_sort(values[:mid], key), merge_sort(values[mid:], key)
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if str(key(left[i])).casefold() <= str(key(right[j])).casefold():
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

def insertion_sort(items, key=lambda x: x):
    """Stable insertion sort; O(n^2) time worst case, O(1) auxiliary space."""
    result = list(items)
    for i in range(1, len(result)):
        item, j = result[i], i - 1
        while j >= 0 and str(key(result[j])).casefold() > str(key(item)).casefold():
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = item
    return result
