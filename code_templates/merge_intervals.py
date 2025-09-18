### Merge Intervals
import sys


class Interval:
    def __init__(self, start, end):
        self.start = start
        self.end = end


def create_interval(arr):
    out = []
    for s, e in arr:
        out.append(Interval(s, e))
    return out


def is_overlap(first, second):
    if second.start <= first.end:
        return True
    else:
        return False


def merge_helper(first, second):
    return Interval(first.start, max(first.end, second.end))


# O(N*Log(N))
def merge_interval(arr):
    if len(arr) < 2:
        return arr

    # sort
    arr.sort(key=lambda x: x.start)

    # merge
    arr_merged = []
    first_interval = arr[0]
    arr_merged.append(first_interval)
    for second_interval in arr[1:]:
        # check if first_interval and second_interval overlap
        if is_overlap(first_interval, second_interval):
            arr_merged.pop()
            new_interval = merge_helper(first_interval, second_interval)
            arr_merged.append(new_interval)
            first_interval = new_interval
        else:
            arr_merged.append(second_interval)
            first_interval = second_interval

    return arr_merged


### Is there any overlap in the given list of intervals
# O(N*logN)
def is_overlap_any(arr):
    if len(arr) < 2:
        return arr

    # sort
    arr.sort(key=lambda x: x.start)

    # check if there's overlap
    for i in range(1, len(arr)):
        curr = arr[i]
        prev = arr[i-1]
        if is_overlap(prev, curr):
            return True

    return False


### Insert interval in a sorted list of non-overlapping intervals
# [[1,4], [5,8], [9,11]]; [3,6] => [[1,8],[9,11]]
# [[1,4], [3,6], [5,8], [9,11]] =>
# Idea: Insert at the right extreme using binary search -> Traverse from the point of insertion till the end of the array
def binary_search(arr, target):
    left = 0
    right = len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid].start > target.start:
            right = mid
        else:
            left = mid + 1
    return left


def merge_interval_only(arr):
    if len(arr) < 2:
        return arr

    # merge
    arr_merged = []
    first_interval = arr[0]
    arr_merged.append(first_interval)
    for second_interval in arr[1:]:
        # check if first_interval and second_interval overlap
        if is_overlap(first_interval, second_interval):
            arr_merged.pop()
            new_interval = merge_helper(first_interval, second_interval)
            arr_merged.append(new_interval)
            first_interval = new_interval
        else:
            arr_merged.append(second_interval)
            first_interval = second_interval

    return arr_merged


# O(N)
def insert_interval(arr, interval):
    # get insertion position
    insert_idx = binary_search(arr, interval)

    # traverse from insert_idx - 1 to the end
    return merge_interval_only([arr[insert_idx - 1], interval] + arr[insert_idx:])


### Get intersecting intervals b/w two interval lists both of which are sorted
# O(N+M)
def find_intersection(arr1, arr2):
    if not arr1 or not arr2:
        return []

    i = 0
    j = 0
    out = []
    while i < len(arr1) and j < len(arr2):
        if ((arr1[i].start <= arr2[j].start and is_overlap(arr1[i], arr2[j])) or
            (arr1[i].start > arr2[j].start and is_overlap(arr2[j], arr1[i]))):
            # get overlap
            start = max(arr1[i].start, arr2[j].start)
            end = min(arr1[i].end, arr2[j].end)
            out.append(Interval(start, end))
        if arr1[i].end <= arr2[j].end:
            i += 1
        else:
            j += 1

    return out


### Minimum meeting rooms
"""
[[4,5], [2,3], [2,4], [3,5]]
1: [[2,3], [2,4], [3,5], [4,5]]

2. [3]

3. [3, 4]

4. [4, 5]

5. [5, 5] => 2
"""
def insertion_pt_for_sorted_order(arr, target):
    low = 0
    high = len(arr) - 1
    while low < high:
        mid = (low + high) // 2
        if arr[mid] >= target:
            high = mid
        else:
            low = mid + 1
    return low


# O(N**2)
def find_min_rooms(arr):
    # sort
    arr.sort()
    end_times = []
    for s, e in arr:
        if not end_times:
            end_times.append(e)
        else:
            # check if meeting can be held in any of the existing rooms
            for i, t in enumerate(end_times):
                if s >= t:
                    end_times = end_times[:i] + end_times[i+1:]
                    break
            idx = insertion_pt_for_sorted_order(end_times, e)
            end_times = end_times[:idx] + [e] + end_times[idx:]
    return len(end_times)


# solve with min-heap
import heapq


# O(NlogN)
def find_min_rooms(arr):
    # sort
    arr.sort()
    end_times = [arr[0][1]]
    heapq.heapify(end_times) # logN
    for i in range(1, len(arr)-1):
        curr_time = arr[i][0]
        earliest_time = heapq.nsmallest(1, end_times) # logN
        if earliest_time[0] <= curr_time:
            heapq.heappop(end_times) # logN
        heapq.heappush(end_times, curr_time) # logN
    return len(end_times)


### Point at which maximum number of intervals overlap
"""
inp = [[4,5], [2,3], [2,4], [3,5]]
inp_sorted = [[2,3], [2,4], [3,5], [4,5]]
{2: 2, 3: 3, 4: 3, 5: 2}
ans => 3, 4
algo:
1. d = {2: 1, 3: 1}
2. d = {2: 2, 3: 2, 4: 1}
3. d = {2: 2, 3: 3, 4: 2, 5: 1}
4. d = {2: 2, 3: 3, 4: 3, 5: 2}


inp = [[1,4], [3, 6], [], []]
"""
# O(NlogN + N*P) where P >> N
def pt_max_overlap(arr):
    arr.sort()

    d = {}
    for s, e in arr:
        d[s] = d.get(s, 0) + 1
        d[e] = d.get(e, 0) + 1
        for pt in range(s+1, e):
            if pt in d:
                d[pt] += 1

    best_pt = None
    max_overlap = -sys.maxsize
    for k, v in d.items():
        if v > max_overlap:
            max_overlap = v
            best_pt = k

    return best_pt, max_overlap


# O(NlogN + N**2) = O(N**2)
def pt_max_overlap_better(arr):
    arr.sort()

    d = {}
    for s, e in arr:
        for k in d:
            if k > s and k < e:
                d[k] += 1
        d[s] = d.get(s, 0) + 1
        d[e] = d.get(e, 0) + 1

    best_pt = None
    max_overlap = -sys.maxsize
    for k, v in d.items():
        if v > max_overlap:
            max_overlap = v
            best_pt = k

    return best_pt, max_overlap


# doesn't work
def pt_max_overlap_heap(arr):
    # sort
    arr.sort()
    end_times = [(arr[0][1], -1)]
    heapq.heapify(end_times) # O(N)
    prev_end_time = None
    for i in range(1, len(arr)-1):
        curr_start_time = arr[i][0]
        biggest_pt = heapq.nsmallest(1, end_times, key=lambda x: x[1]) # logN
        if prev_end_time is not None and prev_end_time <= curr_start_time:
            heapq.heappop(end_times) # logN
        heapq.heappush(end_times, curr_time) # logN
        prev_end_time = arr[i][1]
    return len(end_times)


### Given a list of intervals representing the arrival and departure times of trains to a train station, \
# our goal is to find the minimum number of platforms required for the train station so that no train has to wait.


### Max cpu load


### Employee free time











