# O(logn) for time and O(1) for memory
def binary_search_iter(nums, target):
    low, high = 0, len(nums)-1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

# O(logn) for time and memory
def binary_search_recur(nums, left, right, target):
    if left > right:
        return -1
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] > target:
        return binary_search_recur(nums, left, mid-1, target)
    else:
        return binary_search_recur(nums, mid+1, right, target)


if __name__ == '__main__':

    nums = [2, 5, 6, 8, 9, 10]
    target = 5

    index = binary_search_iter(nums, target)

    if index != -1:
        print('Element found at index', index)
    else:
        print('Element found not in the list')