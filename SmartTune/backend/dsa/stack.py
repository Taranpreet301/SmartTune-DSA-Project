class PlaybackStack:
    """Custom LIFO stack for recently played songs."""
    def __init__(self):
        self._items = []
    def push(self, item):
        self._items.append(item)
    def pop(self):
        return self._items.pop() if self._items else None
    def peek(self):
        return self._items[-1] if self._items else None
    def view(self):
        return list(reversed(self._items))
