from collections import deque


class Graph:
    def __init__(self, edges, n):
        self.indegree = [0] * n
        self.adj_list = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_list[u].append(v)
            self.indegree[v] += 1

# Time: O(V+E)
def doTopologicalSort(graph, n):
    indegree = graph.indegree
    S = deque([i for i in range(n) if indegree[i] == 0])
    L = []
    while S:
        u = S.pop()
        L.append(u)
        for v in graph.adj_list[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                S.append(v)
    for i in range(n):
        if indegree[i] > 0:
            return None
    return L


def dfs(graph, u, discovered, departure, time):
    discovered[u] = True
    time += 1

    for v in graph.adj_list[u]:
        if not discovered[v]:
            time = dfs(graph, v, discovered, departure, time)

    time += 1
    departure[time] = u

    return time


# O(V+E) time
def topological_sort_departure_time(graph):
    n = len(graph.adj_list)
    discovered = [False for _ in range(n)]
    departure = [-1] * 2 * n
    time = -1

    for i in range(n):
        if not discovered[i]:
            time = dfs(graph, i, discovered, departure, time)

    for i in reversed(range(2 * n)):
        if departure[i] != -1:
            print(departure[i], end=" ")


if __name__ == '__main__':

    # List of graph edges as per the above diagram
    edges = [(0, 6), (1, 2), (1, 4), (1, 6), (3, 0), (3, 4), (5, 1), (7, 0), (7, 1)]

    # total number of nodes in the graph (labelled from 0 to 7)
    n = 8

    # build a graph from the given edges
    graph = Graph(edges, n)

    """
    # Kahn's topological sort
    L = doTopologicalSort(graph, n)

    if L:
        print(L)  # print topological order
    else:
        print('Graph has at least one cycle. Topological sorting is not possible.')
    """
    topological_sort_departure_time(graph)
