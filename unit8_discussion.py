"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # An empty graph or a missing starting node has no traversal.
    if start not in graph:
        return []

    # A FIFO queue visits nearby nodes first. DFS follows a branch before backtracking.
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        # Queue each new neighbor for later processing. Mark it immediately
        # so a cycle or a shared neighbor cannot enqueue it again.
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # Each node is a title. An edge means two titles share a genre, cast member,
    # or audience. Each connection appears in both titles' neighbor lists.
    graph = {
        "Signal Station": ["Cold Orbit", "Silent Relay"],
        "Cold Orbit": ["Signal Station", "Deep Current"],
        "Silent Relay": ["Signal Station", "Deep Current", "Night Harbor"],
        "Deep Current": ["Cold Orbit", "Silent Relay", "Last Beacon"],
        "Night Harbor": ["Silent Relay"],
        "Last Beacon": ["Deep Current"],
    }

    for title, neighbors in graph.items():
        print(f"{title}: {', '.join(neighbors)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    # BFS visits the starting title, then direct matches, then titles two
    # connections away, and so on. List order breaks ties within a level.
    start = "Signal Station"
    print(f"From {start}: {' -> '.join(bfs(graph, start))}")

    # Add a direct connection to a new title in both directions.
    graph["Distant Echo"] = [start]
    graph[start].append("Distant Echo")
    print(f"Added connection: {start} <-> Distant Echo")
    print(f"Updated order: {' -> '.join(bfs(graph, start))}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # An isolated title is visited only when it is the starting point.
    graph["Solo Feature"] = []
    print(f"Isolated title: {bfs(graph, 'Solo Feature')} (only the start is reachable)")

    # A missing start and an empty graph both return an empty list.
    print(f"Missing title: {bfs(graph, 'Unknown Title')} (start was not found)")
    print(f"Empty graph: {bfs({}, start)} (there are no titles to visit)")



if __name__ == "__main__":
    main()
