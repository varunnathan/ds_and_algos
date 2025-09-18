### search
def search_fn(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


### search in an array with duplicates and need left-most insertion point
### arr = [1,2,2,2,3,4,5,5,6]; target = 2; ans = 1
"""
1a. left = 0; right = 9
1b. mid = 4
1c. right = 4
2a. left = 0; right = 4
2b. mid = 2
2c. right = 2
3a. left = 0; right = 2
3b. mid = 1
3c. right = 1
4a. left = 0; right = 1
4b. mid = 0
4c. left = 1
return left
"""
def search_fn(arr, target):
    left = 0
    right = len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] >= target:
            right = mid
        else:
            left = mid + 1
    return left


### search in an array with duplicates and need right-most insertion point
### arr = [1,2,2,2,3,4,5,5,6]; target = 2; ans = 3
"""
1a. left = 0; right = 9
1b. mid = 4
1c. right = 4
2a. left = 0; right = 4
2b. mid = 2
2c. left = 3
3a. left = 3; right = 4
3b. mid = 3
3c. left = 4
return left if we need insertion point and left - 1 if we need index of matching element
"""
def search_fn(arr, target):
    left = 0
    right = len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] > target:
            right = mid
        else:
            left = mid + 1
    return left


### Binary search for greedy problems: find minimum
def search_fn(arr):
    def check(x):
        # problem specific logic
        return BOOLEAN
    left = MIN_POSSIBLE_ANS
    right = MAX_POSSIBLE_ANS
    while left <= right:
        mid = (left + right) // 2
        if check(mid):
            right = mid - 1
        else:
            left = mid + 1
    return left


### Binary search for greedy problems: find maximum
def search_fn(arr):
    def check(x):
        # problem specific logic
        return BOOLEAN
    left = MIN_POSSIBLE_ANS
    right = MAX_POSSIBLE_ANS
    while left <= right:
        mid = (left + right) // 2
        if check(mid):
            left = mid + 1
        else:
            right = mid - 1
    return right

