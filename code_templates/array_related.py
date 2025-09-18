from collections import defaultdict


### number of subarrays that fit an exact criteria - didn't follow
def fn(arr, k):
    counts = defaultdict(int)
    counts[0] = 1
    ans = curr = 0
    for num in arr:
        # do something to change curr
        ans += counts[curr - k]
        counts[curr] += 1
    return ans


### monotonic increasing stack
def fn(arr):
    stack = []
    ans = 0
    for num in arr:
        # for monotonic decreasing, just flip the > to <
        while stack and stack[-1] > num:
            stack.pop()
        stack.append(num)
    return ans