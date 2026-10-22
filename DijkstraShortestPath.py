# Weighted graph Dijkstra shortest-path CLI using dictionary dispatch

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
            raise ValueError("Weight cannot be negative for Dijkstra.")
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    # Compute shortest distances and predecessors from start vertex
    def dijkstra(self, start):
        if start not in self.adj:
            raise KeyError(f"Vertex '{start}' not in graph.")

        distances = {node: float("inf") for node in self.adj}
        previous = {node: None for node in self.adj}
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
                    previous[neighbor] = u
                    heapq.heappush(pq, (new_dist, neighbor))

        return distances, previous

    # Reconstruct shortest path and total cost to target
    def get_path(self, start, target):
        distances, previous = self.dijkstra(start)
        if target not in distances or distances[target] == float("inf"):
            return float("inf"), []

        path = []
        curr = target
        while curr is not None:
            path.append(curr)
            curr = previous[curr]
        path.reverse()
        return distances[target], path


def ui_add_edge(graph):
    u = input("From node: ").strip()
    v = input("To node: ").strip()
    try:
        weight = float(input("Edge weight: ").strip())
        graph.add_edge(u, v, weight)
        print("Edge added.")
    except ValueError as err:
        print(f"Error: {err}")


def ui_distances(graph):
    start = input("Start node: ").strip()
    try:
        distances, _ = graph.dijkstra(start)
        for node, dist in distances.items():
            print(f"  {start} -> {node}: {dist}")
    except KeyError as err:
        print(f"Error: {err}")


def ui_path(graph):
    start = input("Start node: ").strip()
    target = input("Target node: ").strip()
    try:
        cost, path = graph.get_path(start, target)
        if not path:
            print(f"No path from {start} to {target}.")
        else:
            print(f"Path: {' -> '.join(path)} | Total cost: {cost}")
    except KeyError as err:
        print(f"Error: {err}")


def main():
    directed = input("Directed graph? (y/n): ").strip().lower() == "y"
    graph = WeightedGraph(directed=directed)

    # Dictionary dispatch maps actions cleanly without long if/elif chains
    handlers = {
        "edge": ui_add_edge,
        "dist": ui_distances,
        "path": ui_path,
    }

    while True:
        cmd = input("\nCommand (edge/dist/path/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in handlers:
            handlers[cmd](graph)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()