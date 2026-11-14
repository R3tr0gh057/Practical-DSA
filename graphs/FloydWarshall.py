# Floyd-Warshall all-pairs shortest path CLI using dictionary dispatch

class FloydWarshallSolver:
    def __init__(self, vertices):
        if not vertices:
            raise ValueError("At least one vertex is required.")
        self.vertices = list(dict.fromkeys(vertices))
        self.n = len(self.vertices)
        self.index = {node: idx for idx, node in enumerate(self.vertices)}
        self.dist = [[float("inf")] * self.n for _ in range(self.n)]
        self.next_hop = [[None] * self.n for _ in range(self.n)]

        for i in range(self.n):
            self.dist[i][i] = 0
            self.next_hop[i][i] = i

    # Set directed edge weight between u and v
    def add_edge(self, u, v, weight):
        if u not in self.index or v not in self.index:
            raise KeyError("Vertex not found in graph.")
        i, j = self.index[u], self.index[v]
        if weight < self.dist[i][j]:
            self.dist[i][j] = weight
            self.next_hop[i][j] = j

    # Run Floyd-Warshall and return (has_negative_cycle, dist, next_hop)
    def compute(self):
        dist = [row[:] for row in self.dist]
        nxt = [row[:] for row in self.next_hop]

        for k in range(self.n):
            for i in range(self.n):
                if dist[i][k] == float("inf"):
                    continue
                for j in range(self.n):
                    if dist[k][j] == float("inf"):
                        continue
                    candidate = dist[i][k] + dist[k][j]
                    if candidate < dist[i][j]:
                        dist[i][j] = candidate
                        nxt[i][j] = nxt[i][k]

        has_negative_cycle = any(dist[i][i] < 0 for i in range(self.n))
        return has_negative_cycle, dist, nxt

    # Reconstruct shortest path from u to v
    def get_path(self, u, v, dist, nxt):
        if u not in self.index or v not in self.index:
            raise KeyError("Vertex not found in graph.")
        i, j = self.index[u], self.index[v]
        if dist[i][j] == float("inf") or nxt[i][j] is None:
            return []

        path = [u]
        curr = i
        while curr != j:
            curr = nxt[curr][j]
            path.append(self.vertices[curr])
        return path


def cmd_edge(solver):
    u = input("From vertex: ").strip()
    v = input("To vertex: ").strip()
    try:
        weight = float(input("Edge weight: ").strip())
        solver.add_edge(u, v, weight)
        print(f"Edge {u} -> {v} set to {weight}.")
    except (KeyError, ValueError) as err:
        print(f"Error: {err}")


def cmd_matrix(solver):
    neg_cycle, dist, _ = solver.compute()
    if neg_cycle:
        print("Warning: Negative cycle present in graph.")
    header = "     " + " ".join(f"{v:>7}" for v in solver.vertices)
    print(header)
    for r_idx, row in enumerate(dist):
        formatted = " ".join(f"{val:>7}" if val != float("inf") else f"{'INF':>7}" for val in row)
        print(f"{solver.vertices[r_idx]:<4} {formatted}")


def cmd_path(solver):
    u = input("Source vertex: ").strip()
    v = input("Target vertex: ").strip()
    try:
        neg_cycle, dist, nxt = solver.compute()
        if neg_cycle:
            print("Warning: Negative cycle present in graph.")
        path = solver.get_path(u, v, dist, nxt)
        cost = dist[solver.index[u]][solver.index[v]]
        if not path:
            print(f"No path from {u} to {v}.")
        else:
            print(f"Path: {' -> '.join(path)} | Cost: {cost}")
    except KeyError as err:
        print(f"Error: {err}")


def main():
    while True:
        nodes = input("Enter space-separated vertices: ").strip().split()
        try:
            solver = FloydWarshallSolver(nodes)
            break
        except ValueError as err:
            print(f"Error: {err}")

    # Dictionary dispatch for clean command routing
    actions = {
        "edge": cmd_edge,
        "matrix": cmd_matrix,
        "path": cmd_path,
    }

    while True:
        cmd = input("\nCommand (edge/matrix/path/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](solver)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()