class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def construct_BST_helper(root, key):
    if key < root.data:
        if root.left is not None:
            root.left = construct_BST_helper(root.left, key)
        else:
            root.left = Node(data=key)
    else:
        if root.right is not None:
            root.right = construct_BST_helper(root.right, key)
        else:
            root.right = Node(data=key)
    return root

# Time: O(h) where h - height of the tree; Memory: O(h)
def construct_BST(keys):
    root = None
    for key in keys:
        if root is None:
            root = Node(data=key)
        else:
            root = construct_BST_helper(root, key)
    return root


def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)

# Time: O(h); Memory: O(h)
def search(root, key, parent):
    if root is None:
        print(f"Key {key} not found")
        return
    if root.data == key:
        if parent is None:
            print(f"Key is found at the root node")
        elif root.data < parent.data:
            print(f"Key is the left node of the node with value: {parent.data}")
        else:
            print(f"Key is the right node of the node with value: {parent.data}")
    elif key < root.data:
        search(root.left, key, root)
    else:
        search(root.right, key, root)


def get_min(root):
    curr = root
    while curr.left is not None:
        curr = curr.left
    return curr

# Time: O(n); Memory: O(n) where n-size of BST
def delete_node(root, key):
    parent = None
    curr = root
    while curr is not None and curr.data != key:
        parent = curr
        if key < curr.data:
            curr = curr.left
        else:
            curr = curr.right

    if curr is None:
        print('data not found')
        return root

    if curr.left is None and curr.right is None:
        # leaf node
        if parent is None:
            root = None
        else:
            if parent.left == curr:
                parent.left = None
            else:
                parent.right = None
    elif curr.left is not None and curr.right is not None:
        successor = get_min(curr.right)
        val = successor.data
        delete_node(root, successor.data)
        curr.data = val
    else:
        if curr.left is not None:
            child = curr.left
        else:
            child = curr.right
        if curr != root:
            if parent.left == curr:
                parent.left = child
            else:
                parent.right = child
        else:
            root = child

    return root



if __name__ == '__main__':
    keys = [15, 10, 20, 8, 12, 16]

    root = construct_BST(keys)
    #inorder(root)
    #search(root, 25, None)
    root = delete_node(root, 100)
    inorder(root)