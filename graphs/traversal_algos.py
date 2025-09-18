from collections import deque


### BFS
class Graph:
    def __init__(self, n, edges):
        self.adj_lst = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_lst[u].append(v)
            self.adj_lst[v].append(u)


def bfs(graph):
    n = len(graph.adj_lst)
    discovered = [False for _ in range(n)]

    for u in range(n):
        if not discovered[u]:
            bfs_iterative(graph, u, discovered)


def bfs_iterative(graph, u, discovered):
    n = len(graph.adj_lst)
    discovered[u] = True
    queue = deque([u])

    while queue:
        _len = len(queue)
        while _len > 0:
            node = queue.popleft()
            print(node, end=' ')
            for child in graph.adj_lst[node]:
                if not discovered[child]:
                    queue.append(child)
                    discovered[child] = True
            _len -= 1


def dfs(graph):
    n = len(graph.adj_lst)
    discovered = [False for _ in range(n)]

    for u in range(n):
        if not discovered[u]:
            dfs_recursive(graph, u, discovered)


def dfs_recursive(graph, u, discovered):
    discovered[u] = True
    print(u, end=' ')

    for v in graph.adj_lst[u]:
        if not discovered[v]:
            dfs_recursive(graph, v, discovered)


if __name__ == "__main__":
    edges = [
        # Notice that node 0 is unconnected
        (1, 2), (1, 7), (1, 8), (2, 3), (2, 6), (3, 4),
        (3, 5), (8, 9), (8, 12), (9, 10), (9, 11)
    ]

    # total number of nodes in the graph (labelled from 0 to 12)
    n = 13

    graph = Graph(n, edges)

    #bfs(graph)

    dfs(graph)


