"""
#176  Clone Graph   [Medium | Must]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/clone-graph/
Problem  : Deep-copy (clone) a connected undirected graph given a reference to one node.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/176_clone_graph.py
"""

# ---------------- Approach 1: Brute Force (two passes: create all nodes, then connect) ----------------
# Idea: pass 1 - BFS to discover every node and create an empty copy of each.
#       pass 2 - go through the originals again and connect each copy to the copies of the neighbours.
# Time: O(V + E)   Space: O(V)
class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph_brute(node):
    if node is None:
        return None
    copies = {}                             # original node -> its copy
    queue = [node]
    copies[node] = GraphNode(node.val)
    order = []
    while queue:                            # pass 1: create copies
        current = queue.pop(0)
        order.append(current)
        for neighbour in current.neighbors:
            if neighbour not in copies:
                copies[neighbour] = GraphNode(neighbour.val)
                queue.append(neighbour)
    for original in order:                  # pass 2: connect copies
        for neighbour in original.neighbors:
            copies[original].neighbors.append(copies[neighbour])
    return copies[node]


# ---------------- Approach 2: Optimal (single DFS with a HashMap) ----------------
# Idea: DFS. The dictionary maps original -> copy, so a node reached again (a cycle) is
#       not copied twice. Create the copy and connect neighbours in the same pass.
# Time: O(V + E)   Space: O(V)
def clone_graph_optimal(node):
    copies = {}

    def dfs(original):
        if original in copies:
            return copies[original]         # already cloned
        copy = GraphNode(original.val)
        copies[original] = copy             # register BEFORE recursing (stops infinite loops)
        for neighbour in original.neighbors:
            copy.neighbors.append(dfs(neighbour))
        return copy

    return dfs(node) if node else None


# ---------------- Test ----------------
def build_graph(adjacency):
    """adjacency[i] = list of neighbour labels of node i+1. Returns node 1."""
    nodes = [GraphNode(i + 1) for i in range(len(adjacency))]
    for i, neighbours in enumerate(adjacency):
        nodes[i].neighbors = [nodes[label - 1] for label in neighbours]
    return nodes[0]


def graph_to_adjacency(start):
    """Read a graph back into [[neighbour labels], ...] ordered by node label."""
    seen = {start}
    stack = [start]
    while stack:
        current = stack.pop()
        for neighbour in current.neighbors:
            if neighbour not in seen:
                seen.add(neighbour)
                stack.append(neighbour)
    return [[n.val for n in node.neighbors] for node in sorted(seen, key=lambda x: x.val)]


if __name__ == "__main__":
    adjacency = [[2, 4], [1, 3], [2, 4], [1, 3]]            # expected the same adjacency list
    original = build_graph(adjacency)
    copy_b = clone_graph_brute(original)
    copy_o = clone_graph_optimal(original)
    print("Brute  :", graph_to_adjacency(copy_b), "is a new object:", copy_b is not original)
    print("Optimal:", graph_to_adjacency(copy_o), "is a new object:", copy_o is not original)
