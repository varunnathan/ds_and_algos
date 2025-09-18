from collections import deque


class Node:
    def __init__(self, v=None, left=None, right=None):
        self.value = v
        self.left = left
        self.right = right

# Time: O(n); Memory: BT's height = O(n)
def is_identical(x, y):
    if x is None and y is None:
        return True

    return (x is not None and y is not None) and x.value == y.value and is_identical(x.left, y.left) and is_identical(x.right, y.right)

# Time: O(n); Memory: O(n)
def is_identical_iterative(x, y):
    if x is None and y is None:
        return True

    if x is None or y is None:
        return False

    stack = deque()
    stack.append((x, y))

    while stack:
        n1, n2 = stack.pop()

        if n1.value != n2.value:
            return False

        if n1.left and n2.left:
            stack.append((n1.left, n2.left))
        elif n1.left or n2.left:
            return False

        if n1.right and n2.right:
            stack.append((n1.right, n2.right))
        elif n1.right or n2.right:
            return False

    return True


if __name__ == '__main__':

    # construct the first tree
    x = Node(15)
    x.left = Node(10)
    x.right = Node(20)
    x.left.left = Node(8)
    x.left.right = Node(12)
    x.right.left = Node(16)
    x.right.right = Node(25)

    # construct the second tree
    y = Node(15)
    y.left = Node(10)
    y.right = Node(20)
    y.left.left = Node(8)
    y.left.right = Node(12)
    y.right.left = Node(16)
    y.right.right = Node(25)

    if is_identical(x, y):
        print('The given binary trees are identical')
    else:
        print('The given binary trees are not identical')