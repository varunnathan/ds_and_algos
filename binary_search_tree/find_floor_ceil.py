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

# O(n)
def findFloorCeil(root, floor, ceil, key):
    if root is None:
        return floor, ceil
    if key == root.data:
        return root.data, root.data
    elif key < root.data:
        return findFloorCeil(root.left, floor, root.data, key)
    else:
        return findFloorCeil(root.right, root.data, ceil, key)


if __name__ == '__main__':

    keys = [2, 4, 6, 8, 9, 10, 12]

    root = None
    for key in keys:
        root = insert(root, key)

    # find the ceil and floor for each key
    for i in range(15):
        floor, ceil = findFloorCeil(root, None, None, i)

        print(i, end=' —> ')
        print('Floor is', floor if floor else -1, end=' and ')
        print('Ceil is', ceil if ceil else -1)