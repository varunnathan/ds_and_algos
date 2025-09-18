from collections import deque


# A class to represent a graph object
class Graph:
    # Constructor
    def __init__(self, edges, n):
        # A list of lists to represent an adjacency list
        self.adjList = [[] for _ in range(n)]

        # add edges to the directed graph
        for (src, dest) in edges:
            self.adjList[src].append(dest)

# Time: O(V.E)
# Perform BFS on graph `graph` starting from vertex `v`
def findTotalPaths(graph, src, dest, m):
    # create a queue for doing BFS
    q = deque()

    # enqueue current vertex and the current depth of BFS
    # (how far away the current node is from the source)
    q.append((src, 0))

    # stores number of paths from source to destination having exactly `m` edges
    count = 0

    # loop till queue is empty
    while q:

        # dequeue front node
        vertex, depth = q.popleft()

        # if the destination is reached and BFS depth is equal to `m`, update count
        if vertex == dest and depth == m:
            count = count + 1

        # don't consider nodes having a BFS depth more than `m`.
        # This check will result in optimized code and handle cycles
        # in the graph (otherwise, the loop will never break)
        if depth > m:
            break

        # do for every adjacent vertex `u` of `v`
        for u in graph.adjList[vertex]:
            # enqueue every vertex (discovered or undiscovered)
            q.append((u, depth + 1))

    # return number of paths from source to destination
    return count


if __name__ == '__main__':
    # List of graph edges as per the above diagram
    edges = [
        (0, 6), (0, 1), (1, 6), (1, 5), (1, 2), (2, 3), (3, 4),
        (5, 2), (5, 3), (5, 4), (6, 5), (7, 6), (7, 1)
    ]

    # total number of nodes in the graph
    n = 8

    # construct graph
    graph = Graph(edges, n)

    src, dest = 0, 3
    m = 4

    # Do modified BFS traversal from the source vertex src
    print(findTotalPaths(graph, src, dest, m))