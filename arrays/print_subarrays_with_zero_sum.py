# Time: O(n**2); Memory: O(n)
def hashing_based(arr):
    d = {}
    d[0] = [-1]
    running_sum = 0
    for i in range(len(arr)):
        running_sum += arr[i]
        if running_sum in d:
            for idx in d[running_sum]:
                print((idx+1, i))
        if running_sum not in d:
            d[running_sum] = []
        d[running_sum].append(i)