from collections import deque


class Graph:
    def __init__(self, edges, n):
        self.n = n
        self.adj_list = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_list[u].append(v)
            self.adj_list[v].append(u)


def isBipartite(graph):
    discovered = [False] * graph.n
    level = [None] * graph.n
    q = deque()
    u = 0
    discovered[u] = True
    level[u] = 0
    q.append(u)
    while q:
        v = q.popleft()
        for i in graph.adj_list[v]:
            if not discovered[i]:
                discovered[i] = True
                level[i] = level[v] + 1
                q.append(i)
            elif level[i] == level[v]:
                return False
    return True



if __name__ == '__main__':

    # List of graph edges
    # Note that if we add edge (1, 3), the graph becomes non-bipartite
    edges = [(0, 1), (1, 2), (1, 7), (2, 3), (3, 5), (4, 6), (4, 8), (7, 8)]

    # total number of nodes in the graph (0 to 8)
    n = 9

    # build a graph from the given edges
    graph = Graph(edges, n)

    if isBipartite(graph):
        print('Graph is bipartite')
    else:
        print('Graph is not bipartite')