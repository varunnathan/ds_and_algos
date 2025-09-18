class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)


def construct_bst_helper(keys, start, end, root):
    if start > end:
        return root
    mid = (start + end) // 2
    root = Node(data=keys[mid])
    root.left = construct_bst_helper(keys, start, mid-1, root.left)
    root.right = construct_bst_helper(keys, mid+1, end, root.right)
    return root

# Time: O(nlogn); Memory: O(h) where h-height of the BST
def construct_bst(keys):
    keys.sort()
    root = construct_bst_helper(keys, 0, len(keys)-1, None)
    return root


if __name__ == '__main__':
    # input keys
    keys = [15, 10, 20, 8, 12, 16, 25]

    # construct a balanced binary search tree
    root = construct_bst(keys)

    # print the keys in an inorder fashion
    inorder(root)