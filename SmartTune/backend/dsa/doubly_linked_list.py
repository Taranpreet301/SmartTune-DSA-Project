class Node:
    def __init__(self, value):
        self.value, self.prev, self.next = value, None, None

class DoublyLinkedList:
    """Custom doubly linked list with a cursor for previous/next queue navigation."""
    def __init__(self, values=()):
        self.head = self.tail = self.current = None
        self.size = 0
        for value in values:
            self.append(value)
        self.current = self.head

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.size += 1
        if self.current is None:
            self.current = node
        return node

    def to_list(self):
        out, node = [], self.head
        while node:
            out.append(node.value)
            node = node.next
        return out

    def next(self):
        if self.current and self.current.next:
            self.current = self.current.next
        return self.current.value if self.current else None

    def previous(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
        return self.current.value if self.current else None

    def remove(self, value):
        node = self.head
        while node and node.value != value:
            node = node.next
        if not node:
            return False
        if node.prev: node.prev.next = node.next
        else: self.head = node.next
        if node.next: node.next.prev = node.prev
        else: self.tail = node.prev
        if self.current is node:
            self.current = node.next or node.prev
        self.size -= 1
        if self.size == 0: self.head = self.tail = self.current = None
        return True
