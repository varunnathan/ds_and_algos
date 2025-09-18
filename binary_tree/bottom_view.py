from collections import deque


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def preorder(root, dist, level, d):
    if root is None:
        return
    if dist not in d or level >= d[dist][1]:
        d[dist] = (root.data, level)
    preorder(root.left, dist-1, level+1, d)
    preorder(root.right, dist+1, level+1, d)

# Time: O(nlog(n)); Memory: O(n)
def print_bottom_view(root):
    d = {}
    preorder(root, 0, 0, d)
    for dist in sorted(d.keys()):
        print(d[dist][0], end=" ")


if __name__ == '__main__':
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.right = Node(4)
    root.right.left = Node(5)
    root.right.right = Node(6)
    root.right.left.left = Node(7)
    root.right.left.right = Node(8)

    print_bottom_view(root)