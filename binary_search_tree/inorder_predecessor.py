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


def find_maximum(node):
    curr = node
    while curr.right is not None:
        curr = curr.right
    return curr

# Time: O(n) and Memory: O(h)
def find_predecessor(root, prec, key):
    if root is None:
        return prec
    if root.data == key:
        if root.left:
            return find_maximum(root.left)
    elif key < root.data:
        return find_predecessor(root.left, prec, key)
    else:
        prec = root
        return find_predecessor(root.right, prec, key)
    return prec


if __name__ == '__main__':

    keys = [15, 10, 20, 8, 12, 16, 25]

    ''' Construct the following tree
               15
             /    \
            /      \
           10       20
          / \      /  \
         /   \    /    \
        8    12  16    25
    '''

    root = None
    for key in keys:
        root = insert(root, key)

    # find inorder predecessor for each key
    for key in keys:
        prec = find_predecessor(root, None, key)

        if prec:
            print(f'Predecessor of node {key} is {prec.data}')
        else:
            print('The predecessor doesn\'t exist for node', key)