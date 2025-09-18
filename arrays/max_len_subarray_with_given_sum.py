def hashing_based(nums, target):
    d = {}
    d[0] = -1
    running_sum = 0
    _len = 0
    end_idx = -1
    for i in range(len(nums)):
        running_sum += nums[i]
        if running_sum not in d:
            d[running_sum] = i
        if running_sum - target in d and _len < i - d[running_sum - target]:
            _len = i - d[running_sum - target]
            end_idx = i
    return (end_idx - _len + 1, end_idx)