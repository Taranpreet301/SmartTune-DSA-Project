from flask import Blueprint, jsonify, request
from backend.dsa.doubly_linked_list import DoublyLinkedList
from backend.dsa.queue import SongQueue
from backend.dsa.stack import PlaybackStack
from backend.dsa.searching import linear_search, binary_search
from backend.dsa.sorting import merge_sort, insertion_sort
bp = Blueprint("dsa", __name__, url_prefix="/api/dsa")

@bp.get("/demo")
def demo():
    kind = request.args.get("kind","linked-list")
    data = ["Coffee and Rain","Golden Hourglass","Midnight City Lights","Weekend Signals"]
    if kind == "linked-list":
        linked = DoublyLinkedList(data)
        first = linked.current.value
        second = linked.next()
        previous = linked.previous()
        return jsonify({"name":"Doubly linked list","purpose":"Move backward and forward through a playback queue.",
            "input":data,"steps":[f"Current starts at {first}",f"next() moves to {second}",f"previous() returns to {previous}"],
            "output":linked.to_list(),"time":"O(1) for cursor next/previous; O(n) traversal/search","space":"O(n) nodes"})
    if kind == "queue":
        q=SongQueue()
        q.enqueue("Coffee and Rain"); q.enqueue("Weekend Signals")
        first=q.dequeue()
        return jsonify({"name":"Queue (FIFO)","purpose":"Upcoming song requests are handled in arrival order.","input":["Coffee and Rain","Weekend Signals"],
            "steps":["enqueue Coffee and Rain","enqueue Weekend Signals",f"dequeue returns {first}"],"output":["Weekend Signals"],"time":"O(1) enqueue; O(n) dequeue in this simple list version","space":"O(n)"})
    if kind == "stack":
        s=PlaybackStack(); s.push("Coffee and Rain"); s.push("Weekend Signals"); top=s.pop()
        return jsonify({"name":"Stack (LIFO)","purpose":"Keep playback history with newest item on top.","input":["Coffee and Rain","Weekend Signals"],
            "steps":["push Coffee and Rain","push Weekend Signals",f"pop returns {top}"],"output":s.view(),"time":"O(1) push/pop","space":"O(n)"})
    if kind == "search":
        q=request.args.get("q","Weekend Signals")
        r=linear_search(data,q)
        return jsonify({"name":"Linear search","purpose":"Check values one by one; works on unsorted input.","input":data,"steps":[f"Check index {x['index']}: {x['value']} -> {'match' if x['match'] else 'no match'}" for x in r["steps"]],
            "output": {"query":q,"index":r["index"]},"time":"O(n)","space":"O(1) auxiliary"})
    if kind == "binary":
        ordered=sorted(data,key=str.casefold); q=request.args.get("q","Weekend Signals")
        r=binary_search(ordered,q)
        return jsonify({"name":"Binary search","purpose":"Search a sorted list by halving the search interval.","input":ordered,"steps":[f"low={x['low']}, mid={x['mid']} ({x['value']}), high={x['high']}" for x in r["steps"]],
            "output":{"query":q,"index":r["index"]},"time":"O(log n)","space":"O(1)"})
    if kind == "sort":
        out=merge_sort(data)
        return jsonify({"name":"Merge sort","purpose":"Sort the library with divide and conquer.","input":data,"steps":["Split into smaller lists","Sort each half recursively","Merge the sorted halves"],"output":out,"time":"O(n log n)","space":"O(n)"})
    if kind == "insertion":
        out=insertion_sort(data)
        return jsonify({"name":"Insertion sort","purpose":"Build a sorted prefix by inserting each next item in the correct place.","input":data,"steps":["Start with the first item as a sorted prefix","Insert each next item into its position"],"output":out,"time":"O(n²) worst case","space":"O(1) auxiliary"})
    return jsonify({"error":"Unknown DSA demo."}),400
