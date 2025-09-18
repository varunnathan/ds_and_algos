"""
Two traversals:
1. Start from a random vertex and check if every other vertex can be visited
2. Reverse the edges and start from the same vertex and check if every other vertex can be visited
"""
class Graph:
    def __init__(self, n, edges):
        self.adj_lst = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_lst[u].append(v)


def dfs(graph, u, discovered):
    discovered[u] = True

    for v in graph.adj_lst[u]:
        if not discovered[v]:
            dfs(graph, v, discovered)


def is_strongly_connected(graph):
    u = 0
    n = len(graph.adj_lst)
    discovered = [False for _ in range(n)]

    dfs(graph, u, discovered)

    for b in discovered:
        if not discovered[b]:
            return False

    # reverse the edges
    edges = [(j, i) for i in range(n) for j in graph.adj_lst[i]]
    graph1 = Graph(n, edges)

    discovered = [False for _ in range(n)]

    dfs(graph1, u, discovered)

    for b in discovered:
        if not discovered[b]:
            return False

    return True


if __name__ == '__main__':

    # List of graph edges as per the above diagram
    edges = [(0, 4), (1, 0), (1, 2), (2, 1), (2, 4), (3, 1), (3, 2), (4, 3)]

    # total number of nodes in the graph
    n = 5

    # construct graph
    graph = Graph(n, edges)

    # check if the graph is not strongly connected or not
    if is_strongly_connected(graph):
        print('The graph is strongly connected')
    else:
        print('The graph is not strongly connected')


