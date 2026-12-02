# SmartTune Viva Questions and Answers

1. **What is SmartTune?** A local music-player web app that demonstrates DSA.
2. **Which frontend technologies are used?** HTML, CSS, JavaScript, and the HTML5 Audio API.
3. **Which backend is used?** Python with Flask.
4. **Which database is used?** SQLite.
5. **Why SQLite?** It is lightweight and requires no separate database server.
6. **What is a REST API?** A set of HTTP endpoints that exchange structured data, usually JSON.
7. **What is a doubly linked list?** Nodes connected to both previous and next nodes.
8. **Why use a linked list for a queue?** It naturally models neighbor navigation in both directions.
9. **What is a queue?** A FIFO structure: first in, first out.
10. **Give a queue example.** Songs requested first are played before later requests.
11. **What is a stack?** A LIFO structure: last in, first out.
12. **How can a stack represent history?** The most recently played item is at the top.
13. **What is a hash table?** A key-value structure using a hash to locate values.
14. **Does SmartTune implement a custom hash table?** No; it honestly uses built-in Python dictionaries and SQLite indexes.
15. **What is linear search?** It checks each item until a match is found.
16. **Linear search complexity?** O(n) worst-case time.
17. **What is binary search?** It halves a sorted search interval each step.
18. **Why must binary-search input be sorted?** The algorithm relies on ordering to discard half the data safely.
19. **Binary search complexity?** O(log n) time.
20. **What is merge sort?** Divide-and-conquer sorting by splitting and merging.
21. **Merge-sort time complexity?** O(n log n).
22. **What is insertion sort?** It inserts each item into an already-sorted prefix.
23. **Insertion-sort worst-case time?** O(n²).
24. **What does FIFO stand for?** First in, first out.
25. **What does LIFO stand for?** Last in, first out.
26. **What does the Audio API do?** It plays, pauses, seeks, and controls browser audio.
27. **Does Flask play the song?** No. Flask serves the audio file; the browser plays it.
28. **Why parameterized SQL?** It helps prevent SQL injection.
29. **What is a foreign key?** A constraint linking records in related tables.
30. **How is data persistent?** SQLite stores song metadata and playlist/history data on disk.
31. **Where are uploaded songs stored?** In `uploads/songs/`.
32. **Why validate file extensions?** To reject unexpected file types.
33. **What is merge sort's extra space?** O(n).
34. **What is a priority queue?** Items are removed according to priority rather than arrival order.
35. **What is a heap?** A tree-based structure commonly used to implement a priority queue.
36. **What are the limitations?** Local-only storage, no user accounts, browser codec differences, and basic upload validation.
37. **How do you test the project?** Run `python -m unittest discover -s tests -v`.
38. **How does a playlist preserve order?** Membership rows store a position.
39. **What happens when a song is deleted?** Playlist membership cascades; history keeps a null song reference.
40. **What improvements are possible?** Authentication, richer metadata, drag-and-drop ordering, and deployment hardening.
