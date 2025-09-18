### One input and opposite ends
import sys
import math


def fn(arr):
    left = ans = 0
    right = len(arr) - 1

    while left < right:
        if condition:
            # do something
            left += 1
        else:
            right -= 1

    return ans


### Two inputs and exhaust both
def fn(arr1, arr2):
    i = j = ans = 0

    while i < len(arr1) and j < len(arr2):
        # do something
        if condition:
            i += 1
        else:
            j += 1

    while i < len(arr1):
        # do something
        i += 1

    while j < len(arr2):
        # do something
        j += 1

    return ans


### Pair with given sum
def sort_method(arr, target):
    arr.sort()

    start = 0
    end = len(arr) - 1
    while start < end:
        if arr[start] + arr[end] == target:
            return (start, end)
        elif arr[start] + arr[end] < target:
            start += 1
        else:
            end -= 1
    return (-1, -1)


def hash_based(arr, target):
    d = {}

    for i, x in enumerate(arr):
        if target - x in d:
            return (d[target - x], i)

        d[x] = i

    return (-1, -1)


### Remove duplicates
"""
Given an array of sorted numbers, remove all duplicates. No extra space. Return length of subarray with no duplicates
arr = [1,2,2,2,3,3,4,5,6,6,7] => [1,2,3,4,5,6,7]
1. i=-1; j=-1; [1,2,2,2,3,3,4,5,6,6,7]
2. i=0; j=0; [1,2,2,2,3,3,4,5,6,6,7]
3. i=1; j=1; [1,2,2,2,3,3,4,5,6,6,7]
4. i=2; j=1; [1,2,2,2,3,3,4,5,6,6,7]
5. i=3; j=1; [1,2,2,2,3,3,4,5,6,6,7]
6. i=4; j=2; [1,2,3,2,3,3,4,5,6,6,7]
7. i=5; j=2; [1,2,3,2,3,3,4,5,6,6,7]
8. i=6; j=3; [1,2,3,4,3,3,4,5,6,6,7]
9. i=7; j=4; [1,2,3,4,5,3,4,5,6,6,7]
10. i=8; j=5; [1,2,3,4,5,6,4,5,6,6,7]
11. i=9; j=5; [1,2,3,4,5,6,4,5,6,6,7]
12. i=10; j=6; [1,2,3,4,5,6,7,5,6,6,7]
=> return j+1
"""
def remove_duplicates_in_place(arr):
    j = 0
    for i in range(1, len(arr)):
        if arr[i] != arr[j]:
            j += 1
            arr[j] = arr[i]
    return j+1


### Remove element
"""
Given an unsorted array of numbers and a key, remove all instances of key in-place and return new length of array
arr = [3, 2, 3, 6, 3, 10, 9, 3], 3
1. i=0; j=0; [3, 2, 3, 6, 3, 10, 9, 3]
2. i=1; j=1; [2, 2, 3, 6, 3, 10, 9, 3]
3. i=2; j=1; [2, 2, 3, 6, 3, 10, 9, 3]
4. i=3; j=2; [2, 6, 3, 6, 3, 10, 9, 3]
5. i=4; j=2; [2, 6, 3, 6, 3, 10, 9, 3]
6. i=5; j=3; [2, 6, 10, 6, 3, 10, 9, 3]
7. i=6; j=4; [2, 6, 10, 9, 3, 10, 9, 3]
8. i=7; j=4; [2, 6, 10, 9, 3, 10, 9, 3]
return j
"""
def remove_element_in_place(arr, target):
    j = 0
    for i in range(len(arr)):
        if arr[i] != target:
            arr[j] = arr[i]
            j += 1
    return j


### triplet sum to zero
"""
Given an array of unsorted numbers, find all unique triplets in it that add up to zero.
arr = [-3, 0, 1, 2, -1, 1, -2]
1. arr = [-3, -2, -1, 0, 1, 1, 2]
2. i=0; ups([], 1, 3)
ups([], 1, 3):
end = 6
a) current = -2 + 2 = 0

"""
def unique_pair_search(triplets, arr, start, target):
    end = len(arr) - 1
    while start < end:
        current = arr[start] + arr[end]
        if current == target:
            triplets.append((-target, arr[start], arr[end]))
            start += 1
            end -= 1

            while start > 0 and start < end and arr[start] == arr[start-1]:
                start += 1

            while end < len(arr) - 1 and start < end and arr[end] == arr[end+1]:
                end -= 1

        elif current > target:
            end -= 1
        else:
            start += 1

# O(N**2) time and O(N) space
def triplet_zero_sum_unique(arr):
    arr.sort()

    triplets = []
    for i in range(len(arr)):
        if (i > 0) and (arr[i] == arr[i-1]):
            continue
        unique_pair_search(triplets, arr, i+1, -arr[i])

    return triplets


### Triplet sum close to target
"""
Given an array of unsorted numbers and a targetSum, find a triplet in the array whose sum is as close to the 
targetSum as possible, return the sum of the triplet. If there are more than one such triplet, return the sum
of the triplet with the smallest sum.
target_diff         smallest_diff
-5                  5
-5                  3
5                   -5                  1
5                   3
-5                  -7                  1
5                   7                   1
"""
def triplet_sum_close_to_target(arr, target):
    arr.sort()

    smallest_diff = sys.maxsize
    for i in range(len(arr) - 1):
        start = i + 1
        end = len(arr) - 1
        while start < end:
            target_diff = target - arr[i] - arr[start] - arr[end]
            if target_diff == 0:
                return target - target_diff
            """
            if abs(target_diff) < abs(smallest_diff):
                smallest_diff = target_diff
            """

            if ((abs(target_diff) < abs(smallest_diff)) or
                (abs(target_diff) == abs(smallest_diff) and target_diff > smallest_diff)):
                smallest_diff = target_diff

            if target_diff > 0:
                start += 1
            else:
                end -= 1

    return target - smallest_diff


### Triplets with smaller sum
"""
(0, 5, 9) => (0, 5, 9), (0, 5, 8), (0, 5, 7), (0, 5, 6)
(0, 6, 9) => (0, 6, 9), (0, 6, 8), (0, 6, 7)
"""
def count_triplets_with_smaller_sum(arr, target):
    arr.sort()

    count = 0
    for i in range(len(arr) - 1):
        count += count_pair_sum_helper(arr, target - arr[i], i+1)

    return count


def count_pair_sum_helper(arr, target, start):
    end = len(arr) - 1

    count = 0
    while start < end:
        if arr[start] + arr[end] < target:
            count += end - start
            start += 1
        else:
            end -= 1

    return count

# O(N**3) time and O(N) space
def triplets_with_smaller_sum(arr, target):
    arr.sort()

    triplets = []
    for i in range(len(arr) - 1):
        pair_sum_helper(triplets, arr, target - arr[i], i + 1)

    return triplets


def pair_sum_helper(triplets, arr, target, start):
    first = start - 1
    end = len(arr) - 1
    while start < end:
        if arr[start] + arr[end] < target:
            for i in range(end, start, -1):
                triplets.append((arr[first], arr[start], arr[i]))
            start += 1
        else:
            end -= 1


### Subarrays with Product Less than a Target
"""
Given an array with positive numbers and a targetSum, find all of its contiguous subarrays whose
product is less than the targetSum
arr = [5,3,7,10,12,2]; target = 29; ans = [(5), (5,3), (3), ]

active_pdt = []
1. s=0, e=0; active_pdt = [(5)]; out = [(5)]
2. s=0, e=1; active_pdt = [(3), (5,3)]; out = [(5), (3), (5,3)]
3. s=; e=2; active_pdt = []
"""
def get_all_subarrays(arr):
    out = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)+1):
            out.append(arr[i: j])
    return out


def get_unique_elements(res):
    out = []
    for x in res:
        if x not in out:
            out.append(x)
    return out

# O(N**3) time and O(N) space
def subarray_with_pdt_lt_target(arr, target):
    res = []
    start = 0
    pdt = 1
    for end in range(len(arr)):
        pdt *= arr[end]

        while pdt >= target and start < end:
            pdt /= arr[start]
            start += 1

        res += get_all_subarrays(arr[start: end+1])
        """
        tmp_lst = []
        for i in range(start, end+1):
            tmp_lst = [arr[i]] + tmp_lst
            res.append(tmp_lst)
        """

    return get_unique_elements(res)


### Dutch National Flag Problem
def dnf_sorting(arr):
    low = 0
    high = len(arr) - 1
    i = 0
    while i <= high:
        if arr[i] == 0:
            arr[i], arr[low] = arr[low], arr[i]
            i += 1
            low += 1
        elif arr[i] == 1:
            i += 1
        else:
            arr[i], arr[high] = arr[high], arr[i]
            high -= 1
    return arr


### Quadrapule sum to target
"""
Given an array of unsorted numbers and a targetSum, find all unique quadruplets in it,
whose sum is equal to the targetSum.
"""
def quadruple_sum_to_target(arr, target):
    arr.sort()

    quadruples = []
    for i in range(len(arr) - 2):
        if i > 0 and arr[i] == arr[i-1]:
            continue
        for j in range(i+1, len(arr) - 1):
            if j > (i+1) and arr[j] == arr[j-1]:
                continue
            pair_sum_helper(quadruples, arr, i, j, j+1, target - arr[i] - arr[j])

    return quadruples


def pair_sum_helper(quadruples, arr, first, second, start, target):
    end = len(arr) - 1
    while start < end:
        if arr[start] + arr[end] == target:
            quadruples.append((arr[first], arr[second], arr[start], arr[end]))
            start += 1
            end -= 1

            while start > 0 and start < end and arr[start] == arr[start-1]:
                start += 1

            while end < len(arr) - 1 and start < end and arr[end] == arr[end+1]:
                end -= 1

        elif arr[start] + arr[end] < target:
            start += 1

        else:
            end -= 1


### Comparing Strings containing Backspaces (medium)
def get_next_character(s, ptr):
    backspace_cnt = 0
    while ptr >= 0:
        if s[ptr] == "#":
            backspace_cnt += 1
        elif backspace_cnt > 0:
            backspace_cnt -= 1
        else:
            break
        ptr -= 1
    return ptr


# O(M+N) time and O(1) space
def backspace_compare(s1, s2):
    ptr1 = len(s1) - 1
    ptr2 = len(s2) - 1
    while ptr1 >= 0 or ptr2 >= 0:
        i = get_next_character(s1, ptr1)
        j = get_next_character(s2, ptr2)

        if i < 0 and j < 0:
            return True

        if i < 0 or j < 0:
            return False

        if s1[i] != s2[j]:
            return False

        ptr1 = i - 1
        ptr2 = j - 1

    return True


### Minimum Window Sort
def shortest_window_sort(arr):
    low = 0
    high = len(arr) - 1

    while low < len(arr) - 1 and arr[low] <= arr[low+1]:
        low += 1

    if low == len(arr) - 1:
        return 0

    while high > 0 and arr[high] >= arr[high-1]:
        high -= 1

    subarray_min = sys.maxsize
    subarray_max = -sys.maxsize
    for i in range(low, high+1):
        subarray_min = min(subarray_min, arr[i])
        subarray_max = max(subarray_max, arr[i])

    while low > 0 and arr[low-1] > subarray_min:
        low -= 1

    while high < len(arr) - 1 and arr[high+1] < subarray_max:
        high += 1

    return high - low + 1







