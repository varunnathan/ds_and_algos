import sys
from heapq import heappush, heappop


class Graph:
    def __init__(self, edges, n):
        self.adj_lst = [[] for _ in range(n)]
        for (u, v, w) in edges:
            self.adj_lst[u].append((v, w))


class Node:
    def __init__(self, vertex, weight=0):
        self.vertex = vertex
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight


def get_route(prev, i, route):
    if i >= 0:
        get_route(prev, prev[i], route)
        route.append(i)


# Time: O(E*logV) and Memory: O(V)
def get_shortest_path(graph, source, n):
    pq = []
    heappush(pq, Node(source))

    dist = [sys.maxsize] * n
    dist[source] = 0

    prev = [-1] * n

    done = [False] * n
    done[source] = True

    while pq:
        u = heappop(pq)
        u = u.vertex

        for (v, w) in graph.adj_lst[u]:
            if not done[v] and (dist[u] + w) < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heappush(pq, Node(v, dist[v]))

        done[u] = True

    route = []
    for i in range(n):
        if i != source and dist[i] != sys.maxsize:
            get_route(prev, i, route)
            print(f"Path ({source} -> {i}): Minimum cost = {dist[i]}, Route = {route}")
            route.clear()


if __name__ == "__main__":
    edges = [(0, 1, 10), (0, 4, 3), (1, 2, 2), (1, 4, 4), (2, 3, 9), (3, 2, 7),
             (4, 1, 1), (4, 2, 8), (4, 3, 2)]

    n = 5

    # construct graph
    graph = Graph(edges, n)

    # run the Dijkstra’s algorithm from every node
    for source in range(n):
        get_shortest_path(graph, source, n)