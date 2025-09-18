import sys


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def insert(root, key):
    if root is None:
        return Node(data=key)

    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)

    return root


def swap(root):
    left = root.left
    root.left = root.right
    root.right = left


def is_bst(root, min_key, max_key):
    if root is None:
        return True
    if root.data < min_key or root.data > max_key:
        return False
    return is_bst(root.left, min_key, root.data) and is_bst(root.right, root.data, max_key)

# Time: O(n) and Memory: O(h)
def checkForBST(root):
    if is_bst(root, -sys.maxsize, sys.maxsize):
        print('Yes')
    else:
        print('No')


if __name__ == '__main__':

    keys = [15, 10, 20, 8, 12, 16, 25]

    root = None
    for key in keys:
        root = insert(root, key)

    # swap left and right nodes
    swap(root)
    checkForBST(root)