from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def dfs_recursive(root):
    if root is None:
        return
    ans = 0
    # do something
    if root.left:
        dfs_recursive(root.left)
    if root.right:
        dfs_recursive(root.right)
    return ans


def dfs_iterative(root):
    stack = [root]
    ans = 0
    while stack:
        node = stack.pop()
        # do something
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return ans


def bfs_iterative(root):
    queue = deque([root])
    ans = 0

    while queue:
        current_len = len(queue)
        # do something
        for _ in range(current_len):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return ans