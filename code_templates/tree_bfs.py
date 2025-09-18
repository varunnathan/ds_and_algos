### O(N) time and O(W) space where W is the max number of nodes on any level

### BFS Level Order Traversal
from collections import deque


class BinaryTree:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# O(N) time and space
def level_order(root):
    if root is None:
        return

    queue = deque([root])
    out = []

    while queue:
        current_len = len(queue)
        while current_len > 0:
            current = queue.popleft()

            out.append(str(current.value))

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1

    return "->".join(out)


### Reverse level order traversal
def reverse_level_order(root):
    if root is None:
        return []

    queue = deque([root])
    d = {}
    level = 0

    while queue:
        current_len = len(queue)
        out = []

        while current_len > 0:
            current = queue.popleft()

            out.append(str(current.value))

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1

        d[level] = out

        level += 1

    out = []
    for k in range(level-1, -1, -1):
        out.append(d[k])

    return out


def reverse_level_order_better(root):
    if root is None:
        return []

    queue = deque([root])
    g_out = []

    while queue:
        current_len = len(queue)
        out = []

        while current_len > 0:
            current = queue.popleft()

            out.append(str(current.value))

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1

        g_out = out + g_out

    return g_out


### zigzag traversal
"""
1. [1]
2. [2, 3]
3. [2, 6, 7] => [6, 7, 2]
4. []
"""
def zigzag_traversal(root):
    if root is None:
        return []

    queue = deque([root])
    g_out = []
    is_even = False

    while queue:
        current_len = len(queue)
        out = []
        while current_len > 0:
            if is_even:
                current = queue.pop()
            else:
                current = queue.popleft()

            out.append(current.value)

            if not is_even:
                if current.left:
                    queue.append(current.left)

                if current.right:
                    queue.append(current.right)
            else:
                if current.right:
                    queue.appendleft(current.right)

                if current.left:
                    queue.appendleft(current.left)

            current_len -= 1

        g_out.append(out)

        is_even = not is_even

    return g_out


### level averages in a binary tree
def level_avg_bt(root):
    if root is None:
        return []

    queue = deque([root])
    g_out = []

    while queue:
        current_len = len(queue)
        cnt = current_len
        total = 0
        while current_len > 0:
            current = queue.popleft()

            total += current.value

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1

        g_out.append(total / cnt)

    return g_out


### Minimum depth of a binary tree
def min_depth_bt(root):
    if root is None:
        return 0

    queue = deque([root])
    min_depth = 0

    while queue:
        current_len = len(queue)
        min_depth += 1

        while current_len > 0:
            current = queue.popleft()

            if current.left is None and current.right is None:
                return min_depth

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1


def max_depth_bt(root):
    if root is None:
        return 0

    queue = deque([root])
    max_depth = 0

    while queue:
        current_len = len(queue)
        max_depth += 1

        while current_len > 0:
            current = queue.popleft()

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1

    return max_depth


### level order successor
def level_order_successor(root, key):
    if root is None:
        return None

    queue = deque([root])

    while queue:
        current = queue.popleft()

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)

        if current.value == key:
            break

    if queue:
        return queue.popleft().value

    return None


### Connect Level Order Siblings
"""
Given a binary tree, connect each node with its level order successor.
The last node of each level should point to a null node.
"""
class BinaryTreeWithSiblings:
    def __init__(self, value, left=None, right=None, next=None):
        self.value = value
        self.left = left
        self.right = right
        self.next = next


def level_order_traversal_w_siblings(root):
    if root is None:
        return None

    queue = deque([root])

    while queue:
        current_len = len(queue)
        prev = None

        while current_len > 0:
            current = queue.popleft()

            if prev is not None:
                prev.next = current
            prev = current

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

            current_len -= 1


def print_level_order(root):
    next_level_root = root
    while next_level_root is not None:
        current = next_level_root
        next_level_root = None
        while current is not None:
            print(current.value)
            if next_level_root is None:
                if current.left:
                    next_level_root = current.left
                elif current.right:
                    next_level_root = current.right
            current = current.next


### Connect All Level Order Siblings
def level_order_traversal_w_all_siblings(root):
    if root is None:
        return None

    queue = deque([root])
    prev = None

    while queue:
        current = queue.popleft()

        if prev is not None:
            prev.next = current
        prev = current

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)


def print_level_order_all(root):
    current = root
    res = "Traversal: "
    while current is not None:
        res += str(current.value) + "->"
        current = current.next
    return res


### Right view of a binary tree
def right_view_bt(root):
    res = []

    if root is None:
        return res

    queue = deque([root])

    while queue:
        current_len = len(queue)

        for i in range(current_len):
            current = queue.popleft()

            if i == current_len - 1:
                res.append(current.value)

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

    return res


def left_view_bt(root):
    res = []

    if root is None:
        return res

    queue = deque([root])

    while queue:
        current_len = len(queue)

        for i in range(current_len):
            current = queue.popleft()

            if i == 0:
                res.append(current.value)

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

    return res






