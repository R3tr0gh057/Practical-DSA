# Topological sort interactive CLI using dictionary dispatch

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


def cmd_edge(graph):
    u = input("Prerequisite / source node: ").strip()
    v = input("Dependent / target node: ").strip()
    if not u or not v:
        print("Both nodes must be non-empty.")
        return
    graph.add_edge(u, v)
    print(f"Added edge {u} -> {v}.")


def cmd_sort(graph):
    has_cycle, order = graph.sort_with_cycle_check()
    if has_cycle:
        print("Cycle detected: graph is not a DAG.")
    else:
        print("Topological order:", " -> ".join(order))


def cmd_info(graph):
    info = graph.summary()
    print(f"Vertices: {info['vertices']} | Edges: {info['edges']}")


def main():
    graph = DirectedGraph()
    # Dictionary dispatch for clean command handling
    dispatcher = {
        "edge": cmd_edge,
        "sort": cmd_sort,
        "info": cmd_info,
    }

    while True:
        cmd = input("\nCommand (edge/sort/info/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in dispatcher:
            dispatcher[cmd](graph)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()