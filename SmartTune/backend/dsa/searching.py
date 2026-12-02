def linear_search(items, query, key=lambda x: x):
    q = str(query).casefold()
    steps = []
    for i, item in enumerate(items):
        steps.append({"index": i, "value": key(item), "match": str(key(item)).casefold() == q})
        if str(key(item)).casefold() == q:
            return {"index": i, "steps": steps, "algorithm": "Linear search"}
    return {"index": -1, "steps": steps, "algorithm": "Linear search"}

def binary_search(items, query, key=lambda x: x):
    """Binary search expects items already sorted by key (case-insensitive)."""
    q = str(query).casefold()
    lo, hi, steps = 0, len(items) - 1, []
    while lo <= hi:
        mid = (lo + hi) // 2
        value = str(key(items[mid])).casefold()
        steps.append({"low": lo, "mid": mid, "high": hi, "value": key(items[mid])})
        if value == q:
            return {"index": mid, "steps": steps, "algorithm": "Binary search"}
        if value < q: lo = mid + 1
        else: hi = mid - 1
    return {"index": -1, "steps": steps, "algorithm": "Binary search"}
