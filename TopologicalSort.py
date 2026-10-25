# Topological sort using Kahn's algorithm (BFS indegree approach)

from collections import deque


class DirectedGraph:
    def __init__(self):
        self.adj = {}
        self.indegree = {}

    # Ensure vertex exists in adjacency and indegree maps
    def add_vertex(self, u):
        if u not in self.adj:
            self.adj[u] = []
            self.indegree[u] = 0

    # Add directed edge u -> v (u must precede v)
    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)
        self.indegree[v] += 1

    # Compute topological ordering; returns None if a cycle exists
    def kahn_sort(self):
        indeg = dict(self.indegree)
        queue = deque([node for node, deg in indeg.items() if deg == 0])
        order = []

        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    queue.append(v)

        if len(order) != len(self.adj):
            return None
        return order


def main():
    g = DirectedGraph()
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]:
        g.add_edge(u, v)
    print("Topological order:", g.kahn_sort())


if __name__ == "__main__":
    main()