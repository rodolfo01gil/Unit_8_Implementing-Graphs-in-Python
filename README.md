Unit 8 Discussion: Breadth-First Search (BFS)
Overview
This assignment explored graph traversal using Breadth-First Search (BFS) on a streaming recommendation graph.
Learning Objectives
- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior
Requirements
1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.
Implementation and results
I represented six titles with a dictionary of adjacency lists. Each connection appeared in both titles' neighbor lists. I used a deque to visit titles in first-in, first-out order and a set to mark each title when it entered the queue.
- Original order: Signal Station → Cold Orbit → Silent Relay → Deep Current → Night Harbor → Last Beacon.
- Updated order: Signal Station → Cold Orbit → Silent Relay → Distant Echo → Deep Current → Night Harbor → Last Beacon. The new connection placed Distant Echo one hop from Signal Station.
- Edge cases: Starting at Solo Feature returned just that title. A missing start and an empty graph each returned an empty list.
The traversal took O(V + E) time for the reachable vertices and their edges and used O(V) extra space for the queue, visited set, and result.
Discussion Board Reflection
After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:
1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.
Reflection
This assignment helped me understand how an adjacency list represented a network of related titles and how BFS used a queue to explore that network. I started with six titles and connected them through shared characteristics such as genre, cast, or audience. Adding a direct connection to Distant Echo placed it alongside the other one-hop matches, ahead of titles farther away.

The main implementation challenge was handling cycles and shared neighbors. Two titles could both lead to Deep Current, so I marked each title visited when I added it to the queue. That kept the same title from entering the queue twice. I also added examples for an isolated title, a missing starting title, and an empty graph.

BFS explored one level at a time, which made it a good fit for finding titles with the fewest relationship hops from a starting title. A streaming platform could collect those nearby titles and then rank them by popularity. DFS would follow one branch before backtracking. I would use it to explore a chain of related genres for niche titles, with a depth limit to keep the recommendations relevant.
