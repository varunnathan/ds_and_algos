from collections import deque


class Graph:
    def __init__(self, edges, n):
        self.adj_list = [[] for _ in range(n)]
        for src, dest in edges:
            self.adj_list[src].append(dest)
            self.adj_list[dest].append(src)

# Time: O(V+E)
def BFS(graph, i, discovered):
    discovered[i] = True
    q = deque()
    q.append(i)
    while q:
        u = q.popleft()
        print(u, end=" ")
        for v in graph.adj_list[u]:
            if not discovered[v]:
                discovered[v] = True
                q.append(v)

# Time: O(V+E)
def DFS(graph, i, discovered):
    discovered[i] = True
    print(i, end=" ")
    for u in graph.adj_list[i]:
        if not discovered[u]:
            DFS(graph, u, discovered)


if __name__ == '__main__':

    # List of graph edges as per the above diagram
    edges = [
        (1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (5, 9),
        (5, 10), (4, 7), (4, 8), (7, 11), (7, 12)
        # vertex 0, 13, and 14 are single nodes
    ]

    # total number of nodes in the graph (labelled from 0 to 14)
    n = 15

    # build a graph from the given edges
    graph = Graph(edges, n)

    # to keep track of whether a vertex is discovered or not
    discovered = [False] * n

    # create a queue for doing BFS
    q = deque()

    # Perform BFS traversal from all undiscovered nodes to
    # cover all connected components of a graph
    for i in range(n):
        if not discovered[i]:
            BFS(graph, i, discovered)