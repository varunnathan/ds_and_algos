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

# Time: O(n)
def LCA_recursive(root, x, y):
    if root is None:
        return None
    if root.data < min(x.data, y.data):
        return LCA_recursive(root.right, x, y)
    elif root.data > max(x.data, y.data):
        return LCA_recursive(root.left, x, y)
    return root


def search(root, x):
    while root is not None:
        if x.data < root.data:
            root = root.left
        elif x.data > root.data:
            root = root.right
        else:
            return True
    return False


def LCA(root, x, y):
    if root is None or not search(root, x) or not search(root, y):
        return
    lca = LCA_recursive(root, x, y)
    if lca:
        print('LCA is', lca.data)
    else:
        print('LCA does not exist')


if __name__ == '__main__':
    keys = [15, 10, 20, 8, 12, 16, 25]
    root = None
    for key in keys:
        root = insert(root, key)

    LCA(root, root.left.left, root.left.right)