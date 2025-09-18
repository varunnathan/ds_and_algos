def first_and_last_occurrence(nums, target):
    low, high = 0, len(nums)-1
    _first = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            _first = mid
            high = mid - 1
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return _first