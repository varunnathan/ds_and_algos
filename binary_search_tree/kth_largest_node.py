import sys


# A class to store a BST node
class Node:

    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


# Recursive function to insert a key into a BST
def insert(root, key):
    # if the root is None, create a new node and return it
    if root is None:
        return Node(key)

    # if the given key is less than the root node, recur for the left subtree
    if key < root.data:
        root.left = insert(root.left, key)

    # if the given key is more than the root node, recur for the right subtree
    else:
        root.right = insert(root.right, key)

    return root


def find_k_largest(root, i, k):
    if root is None:
        return None, i
    right, i = find_k_largest(root.right, i, k)
    if right is not None:
        return right, i
    i += 1
    if i == k:
        return root, i
    return find_k_largest(root.left, i, k)

# Time: O(n); Memory: O(h)
def findKthLargest(root, k):
    res, i = find_k_largest(root, 0, k)
    return res.data


if __name__ == '__main__':

    keys = [15, 10, 20, 8, 12, 16, 25]

    root = None
    for key in keys:
        root = insert(root, key)

    k = 2
    result = findKthLargest(root, k)

    if result != sys.maxsize:
        print(result)
    else:
        print('Invalid Input')