from collections import deque


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

# Time: O(n); Memory: O(n)
def reverse_level_order_traversal(root):
    if root is None:
        return
    q = deque()
    q.append(root)
    s = deque()

    while q:
        node = q.popleft()
        s.append(node.data)
        if node.right:
            q.append(node.right)
        if node.left:
            q.append(node.left)

    while s:
        print(s.pop(), end=" ")


if __name__ == '__main__':
    root = Node(15)
    root.left = Node(10)
    root.right = Node(20)
    root.left.left = Node(8)
    root.left.right = Node(12)
    root.right.left = Node(16)
    root.right.right = Node(25)

    reverse_level_order_traversal(root)