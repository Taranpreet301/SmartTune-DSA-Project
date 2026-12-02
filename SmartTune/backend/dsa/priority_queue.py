import heapq

class PrioritySongQueue:
    """Heap-backed priority queue; lower numeric priority is served first."""
    def __init__(self):
        self._heap, self._sequence = [], 0
    def push(self, item, priority=10):
        heapq.heappush(self._heap, (priority, self._sequence, item))
        self._sequence += 1
    def pop(self):
        return heapq.heappop(self._heap)[2] if self._heap else None
    def __len__(self):
        return len(self._heap)
