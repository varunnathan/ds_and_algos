from collections import deque


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

# Time: O(n); Memory: O(n)
def spiral_order_traversal(root):
    if root is None:
        return

    q = deque()
    q.append(root)
    level = 1

    while q:
        if level % 2 != 0:
            # odd
            size = len(q)
            while size > 0:
                node = q.popleft()
                print(node.data, end=" ")
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                size -= 1
        else:
            # even
            size = len(q)
            while size > 0:
                node = q.pop()
                print(node.data, end=" ")
                if node.right:
                    q.appendleft(node.right)
                if node.left:
                    q.appendleft(node.left)
                size -= 1
        level += 1


def preorder(root, level, d):
    if root is None:
        return
    if level % 2 != 0:
        d.setdefault(level, deque()).append(root.data)
    else:
        d.setdefault(level, deque()).appendleft(root.data)

    preorder(root.left, level+1, d)
    preorder(root.right, level+1, d)

# Time: O(n); Memory: O(n)
def spiral_order_traversal_hashing(root):
    d = {}
    preorder(root, 1, d)
    for k, v in d.items():
        print(" ".join([str(x) for x in v]), end=" ")



if __name__ == '__main__':
    root = Node(15)
    root.left = Node(10)
    root.right = Node(20)
    root.left.left = Node(8)
    root.left.right = Node(12)
    root.right.left = Node(16)
    root.right.right = Node(25)
    root.left.left.left = Node(6)
    root.left.left.right = Node(9)
    root.left.right.left = Node(11)
    root.left.right.right = Node(14)
    root.right.left.left = Node(15)
    root.right.left.right = Node(18)
    root.right.right.left = Node(24)
    root.right.right.right = Node(26)

    #spiral_order_traversal(root)
    spiral_order_traversal_hashing(root)