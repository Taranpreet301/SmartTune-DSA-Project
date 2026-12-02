# DSA Concepts in SmartTune

## Doubly linked list (custom)
Each node stores a value plus `prev` and `next` links. The implementation is in `backend/dsa/doubly_linked_list.py`. Moving from the current node to its neighbor is O(1); traversal is O(n); storage is O(n). Example: A ↔ B ↔ C. From B, `next()` returns C and `previous()` returns B after returning to the prior node in the demo sequence.

## Queue (custom)
`backend/dsa/queue.py` models FIFO upcoming requests. Enqueue A, enqueue B, dequeue returns A. With this simple Python-list implementation enqueue is amortized O(1), dequeue is O(n) because the front is removed; storage O(n).

## Stack (custom)
`backend/dsa/stack.py` models LIFO history. Push A, push B, pop returns B. Push/pop are O(1) amortized; storage O(n).

## Dictionary / hash lookup
Python dictionaries are built-in hash tables. The app uses SQLite indexes and Python dictionaries for data handling, but does not claim a custom hash-table implementation. Average dictionary lookup is O(1), worst case can be O(n).

## Linear search
Checks entries one by one; it works on unsorted data. Worst-case time O(n), auxiliary space O(1). The library search matches title, artist, or album.

## Binary search
Requires a sorted list. It repeatedly halves the interval, giving O(log n) time and O(1) auxiliary space in the iterative implementation. In the API demo, the input is sorted before search. The library's binary option uses binary search to demonstrate title lookup, while broad substring filtering is still applied to show matching tracks.

## Merge sort
Divides a list into halves, sorts each recursively, then merges them. Time O(n log n), auxiliary space O(n). Used to sort the library.

## Insertion sort
Builds a sorted prefix by inserting each item in the correct position. Worst-case time O(n²), auxiliary space O(1) apart from the returned copy. Useful for small lists and comparison.

## Priority queue (optional)
`backend/dsa/priority_queue.py` uses Python's `heapq` as a min-heap. Lower numeric priority is served first. It is a standalone demonstration helper, not the default playlist order.
