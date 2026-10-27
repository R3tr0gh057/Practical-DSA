# Bellman-Ford shortest path interactive CLI using dictionary dispatch

class BellmanFordGraph:
    def __init__(self, vertices):
        if not vertices:
            raise ValueError("Graph requires at least one vertex.")
        self.vertices = list(dict.fromkeys(vertices))
        self.edges = []

    # Add directed weighted edge u -> v
    def add_edge(self, u, v, weight):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Both vertices must be part of the initialized graph.")
        self.edges.append((u, v, weight))

    # Compute shortest distances, predecessors, and negative-cycle flag
    def solve(self, source):
        if source not in self.vertices:
            raise KeyError(f"Source vertex '{source}' not found.")

        dist = {v: float("inf") for v in self.vertices}
        parent = {v: None for v in self.vertices}
        dist[source] = 0

        for _ in range(len(self.vertices) - 1):
            changed = False
            for u, v, w in self.edges:
                if dist[u] != float("inf") and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    changed = True
            if not changed:
                break

        has_negative_cycle = any(
            dist[u] != float("inf") and dist[u] + w < dist[v]
            for u, v, w in self.edges
        )
        return has_negative_cycle, dist, parent

    # Reconstruct path to target node
    def reconstruct_path(self, parent, dist, target):
        if target not in dist or dist[target] == float("inf"):
            return []

        path = []
        curr = target
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()
        return path


def cmd_edge(graph):
    u = input("From vertex: ").strip()
    v = input("To vertex: ").strip()
    try:
        weight = float(input("Edge weight (can be negative): ").strip())
        graph.add_edge(u, v, weight)
        print(f"Added edge {u} -> {v} ({weight}).")
    except (KeyError, ValueError) as err:
        print(f"Error: {err}")


def cmd_distances(graph):
    src = input("Source vertex: ").strip()
    try:
        neg_cycle, dist, _ = graph.solve(src)
        if neg_cycle:
            print("Warning: Negative-weight cycle detected; shortest paths may be invalid.")
        for node, cost in dist.items():
            print(f"  {src} -> {node}: {cost}")
    except KeyError as err:
        print(f"Error: {err}")


def cmd_path(graph):
    src = input("Source vertex: ").strip()
    dst = input("Target vertex: ").strip()
    try:
        neg_cycle, dist, parent = graph.solve(src)
        if neg_cycle:
            print("Warning: Negative-weight cycle detected.")
        path = graph.reconstruct_path(parent, dist, dst)
        if not path:
            print(f"No reachable path from {src} to {dst}.")
        else:
            print(f"Path: {' -> '.join(path)} | Cost: {dist[dst]}")
    except KeyError as err:
        print(f"Error: {err}")


def main():
    while True:
        raw_nodes = input("Enter space-separated vertices: ").strip().split()
        try:
            graph = BellmanFordGraph(raw_nodes)
            break
        except ValueError as err:
            print(f"Error: {err}")

    # Dictionary dispatch for clean command routing
    actions = {
        "edge": cmd_edge,
        "dist": cmd_distances,
        "path": cmd_path,
    }

    while True:
        cmd = input("\nCommand (edge/dist/path/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](graph)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()