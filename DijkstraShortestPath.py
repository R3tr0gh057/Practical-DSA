# Weighted graph representation and Dijkstra shortest-path solver

import heapq


class WeightedGraph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    # Add vertex if not already present
    def add_vertex(self, u):
        if u not in self.adj:
            self.adj[u] = []

    # Add directed or undirected weighted edge
    def add_edge(self, u, v, weight):
        if weight < 0:
            raise ValueError("Dijkstra requires non-negative edge weights.")
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))


def main():
    g = WeightedGraph(directed=False)
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    print("Adjacency list:", g.adj)


if __name__ == "__main__":
    main()