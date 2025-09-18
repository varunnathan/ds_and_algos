import heapq
from math import inf


class Graph:
    def __init__(self, edges, n):
        self.n = n
        self.adj_lst = [[] for _ in range(n)]
        for u, v, weight in edges:
            self.adj_lst[u].append((v, weight))



def find_shortest_path(graph, source, n):
    distances = [inf] * n
    distances[source] = 0
    heap = heapq.heapify([(0, source)])

    while heap:
        curr_dist, curr_node = heapq.heappop(heap)
        if curr_dist > distances[curr_node]:
            continue

        for nei, weight in graph[curr_node]:
            dist = curr_dist + weight
            if dist < distances[nei]:
                distances[nei] = dist
                heapq.heappush(heap, (dist, nei))

    return distances, heap
