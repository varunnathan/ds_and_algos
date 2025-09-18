"""
Input:  {1, 5}, {2, 3}, {4, 6}, {7, 8}, {8, 10}, {12, 15}
Output: {1, 6}, {7, 10}, {12, 15}.
"""
from collections import deque


class Interval:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def __repr__(self):
        return str((self.low, self.high))


def create_input(inp_lst):
    return [Interval(x, y) for x, y in inp_lst]


def is_overlapping(i1, i2):
    if i1.high >= i2.low:
        return True
    else:
        return False

def merge_helper(i1, i2):
    if i1.high >= i2.high:
        return i1
    else:
        return Interval(i1.low, i2.high)

# O(nlog(n))
def merge_intervals(inp_lst):
    intervals = create_input(inp_lst)
    intervals.sort(key=lambda x: x.low)

    stack = deque()
    for interval in intervals:
        if not stack:
            stack.append(interval)
        else:
            if is_overlapping(stack[-1], interval):
                prev_interval = stack.pop()
                stack.append(merge_helper(prev_interval, interval))
            else:
                stack.append(interval)
    return stack


if __name__ == "__main__":
    inp_lst = [(1, 5), (2, 3), (4, 6), (7, 8), (8, 10), (12, 15)]
    print(merge_intervals(inp_lst))
