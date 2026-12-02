import unittest
from backend.dsa.doubly_linked_list import DoublyLinkedList
from backend.dsa.queue import SongQueue
from backend.dsa.stack import PlaybackStack
from backend.dsa.searching import linear_search, binary_search
from backend.dsa.sorting import merge_sort, insertion_sort
from backend.dsa.priority_queue import PrioritySongQueue

class DSATests(unittest.TestCase):
 def test_linked_list_navigation_and_remove(self):
  x=DoublyLinkedList([1,2,3]); self.assertEqual(x.next(),2); self.assertEqual(x.previous(),1); self.assertTrue(x.remove(1)); self.assertEqual(x.to_list(),[2,3])
 def test_queue_fifo_empty(self):
  q=SongQueue(); self.assertIsNone(q.dequeue()); q.enqueue("a"); q.enqueue("b"); self.assertEqual(q.dequeue(),"a"); self.assertEqual(q.peek(),"b")
 def test_stack_lifo(self):
  s=PlaybackStack(); s.push(1); s.push(2); self.assertEqual(s.pop(),2); self.assertEqual(s.view(),[1])
 def test_search(self):
  self.assertEqual(linear_search(["a","b"],"b")["index"],1); self.assertEqual(binary_search(["a","b","c"],"c")["index"],2)
 def test_sort(self):
  self.assertEqual(merge_sort([3,1,2]),[1,2,3]); self.assertEqual(insertion_sort(["b","a"]),["a","b"])
 def test_priority_queue(self):
  q=PrioritySongQueue(); q.push("later",9); q.push("urgent",1); self.assertEqual(q.pop(),"urgent")
if __name__=="__main__": unittest.main()
