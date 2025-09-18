class Graph:
    def __init__(self, edges, n):
        self.adj_list = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_list[u].append(v)


def DFS(graph, i, discovered, arrival, departure, time):
    time += 1
    discovered[i] = True
    arrival[i] = time
    for u in graph.adj_list[i]:
        if not discovered[u]:
            time = DFS(graph, u, discovered, arrival, departure, time)
    time += 1
    departure[i] = time
    return time


if __name__ == '__main__':
    # List of graph edges as per the above diagram
    edges = [(0, 1), (0, 2), (2, 3), (2, 4), (3, 1), (3, 5), (4, 5), (6, 7)]

    # total number of nodes in the graph (labelled from 0 to 7)
    n = 8

    # build a graph from the given edges
    graph = Graph(edges, n)

    arrival = [None] * n
    departure = [None] * n
    discovered = [False] * n
    time = -1

    for i in range(n):
        if not discovered[i]:
            time = DFS(graph, i, discovered, arrival, departure, time)

    for i in range(n):
        print(f'Vertex {i}', (arrival[i], departure[i]))