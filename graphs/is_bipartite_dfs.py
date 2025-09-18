class Graph:
    # Constructor
    def __init__(self, edges=None, n=0):
        # Total number of nodes in the graph
        self.n = n

        # A list of lists to represent an adjacency list
        self.adjList = [[] for _ in range(n)]

        # add edges to the undirected graph
        for (src, dest) in edges:
            self.adjList[src].append(dest)
            self.adjList[dest].append(src)


# Perform DFS on the graph starting from vertex `v`
def DFS(graph, v, discovered, color):
    # do for every edge (v, u)
    for u in graph.adjList[v]:

        # if vertex `u` is explored for the first time
        if not discovered[u]:

            # mark the current node as discovered
            discovered[u] = True

            # current node has the opposite color of that its parent
            color[u] = not color[v]

            # if DFS on any subtree rooted at `v` returns false
            if not DFS(graph, u, discovered, color):
                return False

        # if the vertex has already been discovered and the color of
        # vertex `u` and `v` are the same, then the graph is not bipartite
        elif color[v] == color[u]:
            return False

    return True


# Function to check if a graph is Bipartite using DFS
def isBipartite(graph):
    # to keep track of whether a vertex is discovered or not
    discovered = [False] * graph.n

    # keep track of the color assigned (0 or 1) to each vertex in DFS
    color = [False] * graph.n

    # start from any node as the graph is connected and undirected
    src = 0

    # mark the source vertex as discovered and set its color to 0 (False)
    discovered[src] = True
    color[src] = False

    # call DFS procedure
    return DFS(graph, src, discovered, color)


if __name__ == '__main__':

    # List of graph edges
    edges = [
        (0, 1), (1, 2), (1, 7), (2, 3), (3, 5), (4, 6), (4, 8), (7, 8), (1, 3)
        # if we remove (1, 3) edge, the graph becomes bipartite
    ]

    # total number of nodes in the graph (0 to 8)
    n = 9

    # build a graph from the given edges
    graph = Graph(edges, n)

    if isBipartite(graph):
        print('Graph is bipartite')
    else:
        print('Graph is not bipartite')