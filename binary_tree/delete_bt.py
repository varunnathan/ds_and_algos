class Node:
    def __init__(self, v=None, left=None, right=None):
        self.value = v
        self.left = left
        self.right = right


# Postorder traveral
def delete_bt(root):
    if root is None:
        return

    delete_bt(root.left)
    delete_bt(root.right)

    del root

    root = None