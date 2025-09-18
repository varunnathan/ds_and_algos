### Binary Tree Path Sum
"""
Given a binary tree and a number S,
find if the tree has a path from root-to-leaf such that the sum of all the node values of that path equals S.

Idea:
Backtracking condition:
a) node is none   (OR)
b) path sum > S

Stopping condition:
a) node doesn't have any children   (AND)
b) path sum = S
"""
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


# O(N) time and space
def bt_path_sum(root, path_sum, target_sum):
    if root is None or path_sum > target_sum:
        return False

    if root.left is None and root.right is None and path_sum + root.value == target_sum:
        return True

    left_sum = bt_path_sum(root.left, path_sum + root.value, target_sum)

    right_sum = bt_path_sum(root.right, path_sum + root.value, target_sum)

    return left_sum or right_sum


### all paths for a sum
"""
Link to why all_paths.append(curr_path[:]) instead of all_paths.append(curr_path)
https://stackoverflow.com/questions/65273913/backtracking-problem-with-list-updates-in-the-recurrsive-call
"""
def bt_path_sum_all(root, target_sum):
    all_paths = []
    bt_path_sum_all_helper(root, 0, target_sum, [], all_paths)
    return all_paths

# O(N**2) time and O(N) space
def bt_path_sum_all_helper(root, path_sum, target_sum, curr_path=[], all_paths=[]):
    if root is None:
        return

    curr_path.append(root.value)

    if root.left is None and root.right is None and path_sum + root.value == target_sum:
        all_paths.append(curr_path[:])
    else:
        bt_path_sum_all_helper(root.left, path_sum + root.value, target_sum, curr_path, all_paths)
        bt_path_sum_all_helper(root.right, path_sum + root.value, target_sum, curr_path, all_paths)

    curr_path.pop()


### Given a binary tree, return all root-to-leaf paths
def bt_path(root):
    all_paths = []
    bt_path_helper(root, [], all_paths)
    return all_paths


def bt_path_helper(root, curr_path, all_paths):
    if root is None:
        return

    curr_path.append(root.value)

    if root.left is None and root.right is None:
        all_paths.append(curr_path[:])
    else:
        bt_path_helper(root.left, curr_path, all_paths)
        bt_path_helper(root.right, curr_path, all_paths)

    curr_path.pop()


### Given a binary tree, find the root-to-leaf path with the maximum sum
def bt_path_max_sum(root):
    max_sum = -sys.maxsize
    max_sum = bt_path_max_sum_helper(root, 0, max_sum)
    return max_sum


def bt_path_max_sum_helper(root, _sum, max_sum):
    if root is None:
        return max_sum

    if root.left is None and root.right is None and max_sum < _sum + root.value:
        return _sum + root.value
    else:
        left_sum = bt_path_max_sum_helper(root.left, _sum + root.value, max_sum)
        right_sum = bt_path_max_sum_helper(root.right, _sum + root.value, max_sum)
        return max(left_sum, right_sum)


### Sum of Path Numbers
"""
Given a binary tree where each node can only have a digit (0-9) value, each root-to-leaf path will represent a number.
Find the total sum of all the numbers represented by all paths.
"""
def sum_path_number(root):
    path_sum = 0
    path_sum = sum_path_number_helper(root, path_sum)
    return path_sum

# O(N) time and space
def sum_path_number_helper(root, path_sum):
    if root is None:
        return 0

    if root.left is None and root.right is None:
        return 10 * path_sum + root.value
    else:
        return (sum_path_number_helper(root.left, 10 * path_sum + root.value) +
                sum_path_number_helper(root.right, 10 * path_sum + root.value))


### Path with given sequence
"""
        1
    0       1
1         6     5
seq1 = [1,0,7]
seq2 = [1,1,6]
"""
# O(N) time and space
def is_seq_in_bt_path(root, seq, level=0):
    if root is None:
        return False

    if ((root.value != seq[level]) or (level >= len(seq)) or
        (level == len(seq) - 1 and (root.left is not None or root.right is not None))):
        return False

    if level == len(seq) - 1 and root.left is None and root.right is None and root.value == seq[level]:
        return True
    else:
        return is_seq_in_bt_path(root.left, seq, level + 1) or is_seq_in_bt_path(root.right, seq, level + 1)


### count paths for a sum
"""
Given a binary tree and a number S, find all paths in the tree such that the sum of all the node values of each
path equals S. Please note that the paths can start or end at any node but all paths must follow direction from
parent to child (top to bottom).
"""
def count_bt_path_w_sum(root, target_sum, path_sum=0, cnt=0):
    if root is None:
        return 0

    if path_sum + root.value > target_sum:
        return (count_bt_path_w_sum(root.left, target_sum, path_sum, cnt) +
                count_bt_path_w_sum(root.right, target_sum, path_sum, cnt))
    elif path_sum + root.value == target_sum:
        return cnt + 1
    else:
        return (count_bt_path_w_sum(root.left, target_sum, path_sum + root.value, cnt) +
                count_bt_path_w_sum(root.right, target_sum, path_sum + root.value, cnt))


### diameter of BT
"""
         1
    0       1
1         6     5

0. diameter = 0

1. D(root) = D(1):
left_path = D(0) = 2
right_path = D(1) = 2
diameter = max(0, left_path + right_path) = 4
-> max(left_path, right_path) + 1 = 3

2. D(0):
left_path = D(1) = 1
right_path = 0
diameter = 1
-> 2

3. D(1):
left_path = 0
right_path = 0
diameter = 0
-> 1

4. D(1):
left_path = D(6) = 1
right_path = D(5) = 1
diameter = 2
-> 2
"""









def dfs_traversal(root, out=[]):
    if root is None:
        return

    out.append(root.value)

    if root.left:
        dfs_traversal(root.left)

    if root.right:
        dfs_traversal(root.right)

    return out


def dfs_inorder(root, out=[]):
    if root is None:
        return

    if root.left:
        dfs_inorder(root.left)

    out.append(root.value)

    if root.right:
        dfs_inorder(root.right)

    return out

