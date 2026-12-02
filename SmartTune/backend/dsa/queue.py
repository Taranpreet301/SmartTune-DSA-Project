class SongQueue:
    """Custom FIFO queue for upcoming playback requests."""
    def __init__(self):
        self._items = []
    def enqueue(self, item):
        self._items.append(item)
    def dequeue(self):
        return self._items.pop(0) if self._items else None
    def peek(self):
        return self._items[0] if self._items else None
    def is_empty(self):
        return not self._items
    def __len__(self):
        return len(self._items)
