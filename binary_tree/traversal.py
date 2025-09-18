from collections import deque


class Node:
    def __init__(self, data=None, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


# Recursive function to perform inorder traversal on the tree
def inorder(root):
    # return if the current node is empty
    if root is None:
        return

    # Traverse the left subtree
    inorder(root.left)

    # Display the data part of the root (or current node)
    print(root.data, end=' ')

    # Traverse the right subtree
    inorder(root.right)


def inorderIterative(root):
    # create an empty stack
    stack = deque()

    # start from the root node (set current node to the root node)
    curr = root

    # if the current node is None and the stack is also empty, we are done
    while stack or curr:

        # if the current node exists, push it into the stack (defer it)
        # and move to its left child
        if curr:
            stack.append(curr)
            curr = curr.left
        else:
            # otherwise, if the current node is None, pop an element from the stack,
            # print it, and finally set the current node to its right child
            curr = stack.pop()
            print(curr.data, end=' ')

            curr = curr.right


def preorder(root):
    # return if the current node is empty
    if root is None:
        return

    # Display the data part of the root (or current node)
    print(root.data, end=' ')

    # Traverse the left subtree
    preorder(root.left)

    # Traverse the right subtree
    preorder(root.right)


def preorderIterative(root):
    # return if the tree is empty
    if root is None:
        return

    # create an empty stack and push the root node
    stack = deque()
    stack.append(root)

    # loop till stack is empty
    while stack:

        # pop a node from the stack and print it
        curr = stack.pop()

        print(curr.data, end=' ')

        # push the right child of the popped node into the stack
        if curr.right:
            stack.append(curr.right)

        # push the left child of the popped node into the stack
        if curr.left:
            stack.append(curr.left)


def postorder(root):
    # return if the current node is empty
    if root is None:
        return

    # Traverse the left subtree
    postorder(root.left)

    # Traverse the right subtree
    postorder(root.right)

    # Display the data part of the root (or current node)
    print(root.data, end=' ')


def postorderIterative(root):
    # return if the tree is empty
    if root is None:
        return

    # create an empty stack and push the root node
    stack = deque()
    stack.append(root)

    # create another stack to store postorder traversal
    out = deque()

    # loop till stack is empty
    while stack:

        # pop a node from the stack and push the data into the output stack
        curr = stack.pop()
        out.append(curr.data)

        # push the left and right child of the popped node into the stack
        if curr.left:
            stack.append(curr.left)

        if curr.right:
            stack.append(curr.right)

    # print postorder traversal
    while out:
        print(out.pop(), end=' ')

# Time: O(n); Memory: O(n)
def level_order_traversal_iterative(root):
    if root is None:
        return

    q = deque()
    q.append(root)

    while q:
        node = q.popleft()
        print(node.data, end=" ")
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

def print_level(root, level):
    if root is None:
        return False
    if level == 1:
        print(root.data, end=" ")
        return True
    left = print_level(root.left, level-1)
    right = print_level(root.right, level-1)
    return left or right

# Time: O(n**2); Memory: O(h) where h-height of the tree
def level_order_traversal_recursive(root):
    level = 1
    while print_level(root, level):
        level += 1



if __name__ == "__main__":
    root = Node(15)
    root.left = Node(10)
    root.right = Node(20)
    root.left.left = Node(8)
    root.left.right = Node(12)
    root.right.left = Node(16)
    root.right.right = Node(25)

    #level_order_traversal_iterative(root)
    level_order_traversal_recursive(root)