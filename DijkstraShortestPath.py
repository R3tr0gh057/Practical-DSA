# Weighted graph representation and Dijkstra shortest-path solver

import heapq


class WeightedGraph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    # Ensure vertex exists in adjacency map
    def add_vertex(self, u):
        if u not in self.adj:
            self.adj[u] = []

    # Add edge with non-negative weight
    def add_edge(self, u, v, weight):
        if weight < 0:
            raise ValueError("Dijkstra requires non-negative edge weights.")
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    # Compute shortest distances from source node using a priority queue
    def shortest_distances(self, start):
        if start not in self.adj:
            raise KeyError(f"Start node '{start}' not found in graph.")

        distances = {node: float("inf") for node in self.adj}
        distances[start] = 0
        pq = [(0, start)]

        while pq:
            curr_dist, u = heapq.heappop(pq)
            if curr_dist > distances[u]:
                continue

            for neighbor, weight in self.adj[u]:
                new_dist = curr_dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, neighbor))

        return distances


def main():
    g = WeightedGraph(directed=False)
    for u, v, w in [("A", "B", 4), ("A", "C", 2), ("B", "C", 5), ("B", "D", 10), ("C", "E", 3), ("E", "D", 4)]:
        g.add_edge(u, v, w)
    print("Distances from A:", g.shortest_distances("A"))


if __name__ == "__main__":
    main()