# Time: O(n); Memory: O(n)
def hashing_based(arr, target):
    d = {}
    for i in range(len(arr)):
        v = arr[i]
        if target - v in d:
            return f"Pair found ({v}, {target - v})"
        else:
            d[v] = i
    return "Pair not found"

# Time: O(nlogn); Memory: O(1)
def sorting_based(arr, target):
    arr.sort()
    low, high = 0, len(arr) - 1
    while low < high:
        if arr[low] + arr[high] == target:
            return f"Pair found ({arr[low]}, {arr[high]})"
        elif arr[low] + arr[high] < target:
            low += 1
        else:
            high -= 1
    return "Pair not found"