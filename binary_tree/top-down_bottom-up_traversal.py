from collections import deque


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

# Time: O(n); Memory: O(n)
def top_down_traversal(root):
    if root is None:
        return
    print(root.data, end=" ")
    q1 = deque()
    q2 = deque()
    if root.left and root.right:
        q1.append(root.left)
        q2.append(root.right)
    while q1:
        n = len(q1)
        for _ in range(n):
            node = q1.popleft()
            print(node.data, end=" ")
            if node.left:
                q1.append(node.left)
            if node.right:
                q1.append(node.right)

            node = q2.popleft()
            print(node.data, end=" ")
            if node.right:
                q2.append(node.right)
            if node.left:
                q2.append(node.left)

# Time: O(n.log(n)); Memory: O(n)
def bottom_up_traversal(root):
    if root is None:
        return
    d = {}
    level = 1
    d[level] = [root.data]
    q1 = deque()
    q2 = deque()
    if root.left and root.right:
        q1.append(root.left)
        q2.append(root.right)
    while q1:
        n = len(q1)
        level += 1
        for _ in range(n):
            node = q1.popleft()
            if level not in d:
                d[level] = []
            d[level].append(node.data)
            if node.left:
                q1.append(node.left)
            if node.right:
                q1.append(node.right)

            node = q2.popleft()
            if level not in d:
                d[level] = []
            d[level].append(node.data)
            if node.right:
                q2.append(node.right)
            if node.left:
                q2.append(node.left)
    for k in reversed(d.keys()):
        print(" ".join([str(x) for x in d[k]]), end=" ")


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    root.left.left.left = Node(8)
    root.left.left.right = Node(9)
    root.left.right.left = Node(10)
    root.left.right.right = Node(11)
    root.right.left.left = Node(12)
    root.right.left.right = Node(13)
    root.right.right.left = Node(14)
    root.right.right.right = Node(15)

    #top_down_traversal(root)
    bottom_up_traversal(root)