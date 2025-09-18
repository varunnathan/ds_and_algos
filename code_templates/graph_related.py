from collections import deque


class Graph:
    def __init__(self, edges, n, is_directed=True):
        self.n = n
        self.adj_lst = [[] for _ in range(n)]
        for u, v in edges:
            self.adj_lst[u].append(v)
            if not is_directed:
                self.adj_lst[v].append(u)


def dfs_recursive(graph):
    def dfs(start_node):
        ans = 0
        # do something
        for neighbor_node in graph.adj_lst[start_node]:
            if neighbor_node not in seen:
                seen.add(neighbor_node)
                ans += dfs(neighbor_node)
        return ans
    start_node = 0
    seen = {start_node}
    return dfs(start_node)


def dfs_iterative(graph):
    start_node = 0
    seen = {start_node}
    stack = [start_node]
    ans = 0
    while stack:
        node = stack.pop()
        # do something
        for neighbor_node in graph.adj_lst[node]:
            if neighbor_node not in seen:
                seen.add(neighbor_node)
                stack.append(neighbor_node)
                # do something with ans
    return ans


def bfs_iterative(graph):
    start_node = 0
    seen = {start_node}
    queue = deque([start_node])
    ans = 0
    while queue:
        node = queue.popleft()
        # do something
        for neighbor_node in graph.adj_lst[node]:
            if neighbor_node not in seen:
                seen.add(neighbor_node)
                queue.append(neighbor_node)
                # do something with ans
    return ans

