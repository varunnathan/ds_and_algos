from collections import deque


# A class to represent a graph object
class Graph:
    # Constructor
    def __init__(self, edges, n):
        # A list of lists to represent an adjacency list
        self.adjList = [[] for _ in range(n)]

        # add edges to the graph
        for (src, dest) in edges:
            # Please note that the graph is directed
            self.adjList[src].append(dest)


# Perform BFS on graph `g` starting from a given source vertex
def BFS(g, source, n):
    # create a queue for doing BFS
    q = deque()

    # to keep track of whether a vertex is discovered or not
    discovered = [False] * (n + 1)

    # mark the source vertex as discovered
    discovered[source] = True

    # assign the minimum distance of the source vertex as 0 and
    # enqueue it
    q.append((source, 0))

    # loop till queue is empty
    while q:

        # dequeue front node
        vertex, min_dist = q.popleft()

        # `vertex` stores the number associated with the graph node
        # `min_dist` stores the minimum distance of a node from the starting vertex

        # Stop BFS if the last node is reached
        if vertex == n:
            return min_dist

        # do for every adjacent node of the current node
        for u in g.adjList[vertex]:
            if not discovered[u]:
                # mark it as discovered and enqueue it
                discovered[u] = True

                # assign the minimum distance of the current node
                # one more than the minimum distance of the parent node
                q.append((u, min_dist + 1))


def findMinimumMoves(ladder, snake):
    # total number of nodes in the graph
    n = 10 * 10

    # find all edges involved and store them in a list
    edges = []
    for i in range(n):

        j = 1
        while j <= 6 and i + j <= n:
            src = i

            # update destination if there is any ladder
            # or snake from the current position.

            _ladder = ladder.get(i + j) if (ladder.get(i + j)) else 0
            _snake = snake.get(i + j) if (snake.get(i + j)) else 0

            if _ladder or _snake:
                dest = _ladder + _snake
            else:
                dest = i + j

            # add an edge from src to dest
            edges.append((src, dest))

            j = j + 1

    # construct a directed graph
    g = Graph(edges, n)

    # Find the shortest path between 1 and 100 using BFS
    return BFS(g, 0, n)


if __name__ == '__main__':
    # snakes and ladders are represented using a dictionary.
    ladder = {}
    snake = {}

    # insert ladders into the dictionary
    ladder[1] = 38
    ladder[4] = 14
    ladder[9] = 31
    ladder[21] = 42
    ladder[28] = 84
    ladder[51] = 67
    ladder[72] = 91
    ladder[80] = 99

    # insert snakes into the dictionary
    snake[17] = 7
    snake[54] = 34
    snake[62] = 19
    snake[64] = 60
    snake[87] = 36
    snake[93] = 73
    snake[95] = 75
    snake[98] = 79

    print(findMinimumMoves(ladder, snake))