"""
Input: [5, -2, 9, -7, 3]
RS([5, -2, 9, -7, 3]) => top = 3; RS([5, -2, 9, -7]);
RS([5, -2, 9, -7]) => top = -7; RS([5, -2, 9]);
RS([5, -2, 9]) => top = 9; RS([5, -2]); stack = [-2, 5]; RSI([-2, 5], 9); stack = [-2, 5, 9]
RS([5, -2]) => top = -2; RS([5]); stack = [5]; RSI([5], -2); stack = [-2, 5];
RS([5]) => top = 5; RS([]); stack = []; RSI([], 5); stack = [5];
RS([]) => return

RSI([], 5) => stack = [5]; return
RSI([5], -2) => top = 5; RSI([], -2); stack = [-2]; stack = [-2, 5]
RSI([], -2) => stack = [-2]; return
RSI([-2, 5], 9) => stack = [-2, 5, 9]; return
"""
from collections import deque


def recursive_sorted_insert(stack, key):
    if not stack or key > stack[-1]:
        stack.append(key)
        return
    top = stack.pop()
    recursive_sorted_insert(stack, key)
    stack.append(top)

# O(n**2) time and O(n) memory
def recursive_sort(stack):
    if not stack:
        return
    top = stack.pop()
    recursive_sort(stack)
    recursive_sorted_insert(stack, top)


if __name__ == "__main__":
    stack = deque([5, -2, 9, -7, 3])
    recursive_sort(stack)
    print(stack)


