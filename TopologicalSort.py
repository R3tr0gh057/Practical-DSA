# Topological sort using Kahn's algorithm with cycle detection reporting

from collections import deque


class DirectedGraph:
    def __init__(self):
        self.adj = {}
        self.indegree = {}

    # Ensure vertex exists in graph structures
    def add_vertex(self, u):
        if u not in self.adj:
            self.adj[u] = []
            self.indegree[u] = 0

    # Add directed dependency edge u -> v
    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)
        self.indegree[v] += 1

    # Return (has_cycle, ordering) using Kahn's algorithm
    def sort_with_cycle_check(self):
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

        has_cycle = len(order) != len(self.adj)
        return has_cycle, ([] if has_cycle else order)

    # Summarize vertices and edges
    def summary(self):
        edge_count = sum(len(neighbors) for neighbors in self.adj.values())
        return {"vertices": len(self.adj), "edges": edge_count}


def main():
    g = DirectedGraph()
    for u, v in [("5", "2"), ("5", "0"), ("4", "0"), ("4", "1"), ("2", "3"), ("3", "1")]:
        g.add_edge(u, v)

    has_cycle, order = g.sort_with_cycle_check()
    print("Graph summary:", g.summary())
    if has_cycle:
        print("Cycle detected; topological sort not possible.")
    else:
        print("Valid topological order:", " -> ".join(order))


if __name__ == "__main__":
    main()