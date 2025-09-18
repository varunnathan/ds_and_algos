from collections import deque


class Node:
    def __init__(self, key=None, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


# Recursive function to calculate the height of a given binary tree
# Time: O(n); Memory: O(h) where h is the height of the tree
def height(root):
    # base case: empty tree has a height of 0
    if root is None:
        return 0

    # recur for the left and right subtree and consider maximum depth
    return 1 + max(height(root.left), height(root.right))

# Time: O(n); Memory: O(n)
def height_iterative(root):
    if root is None:
        return 0

    queue = deque()
    queue.append(root)
    height = 0

    while queue:
        size = len(queue)
        while size > 0:
            n = queue.popleft()
            if n.left:
                queue.append(n.left)
            if n.right:
                queue.append(n.right)
            size -= 1
        height += 1
    return height


if __name__ == '__main__':
    root = Node(15)
    root.left = Node(10)
    root.right = Node(20)
    root.left.left = Node(8)
    root.left.right = Node(12)
    root.right.left = Node(16)
    root.right.right = Node(25)

    print('The height of the binary tree is', height_iterative(root))