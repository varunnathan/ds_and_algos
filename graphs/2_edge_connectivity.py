class Graph:
    def __init__(self, n, edges):
        self.adj_lst = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_lst[u].append(v)
            self.adj_lst[v].append(u)

# O(V+E) time
def is_2_edge_connected(graph):
    n = len(graph.adj_lst)
    discovered = [False] * n
    arrival = [False] * n

    parent = -1
    time = -1
    start = 0
    bridges = set()

    time = dfs(graph, start, discovered, arrival, parent, time, bridges)

    return bridges


def dfs(graph, u, discovered, arrival, parent, time, bridges):
    time += 1
    arrival[u] = time
    discovered[u] = True

    t = arrival[u]

    for v in graph.adj_lst[u]:
        if not discovered[v]:
            t = min(t, dfs(graph, v, discovered, arrival, u, time, bridges))
        elif v != parent:
            t = min(t, arrival[v])

    if parent != -1 and t == arrival[u]:
        bridges.add((parent, u))

    return t


if __name__ == '__main__':

    # (u, v) triplet represent undirected edge from vertex `u` to vertex `v`
    edges = [(0, 2), (1, 2), (2, 3), (2, 4), (3, 4), (3, 5)]

    # total number of nodes in the graph (0 to 6)
    n = 6

    # construct graph
    graph = Graph(n, edges)

    bridges = is_2_edge_connected(graph)

    if bridges:
        print('Bridges are', bridges)
    else:
        print('Graph is 2–Edge Connected')
