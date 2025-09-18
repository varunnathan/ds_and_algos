def hashing_based(nums):
    d = {}
    d[0] = -1
    running_sum = 0
    _len = 0
    end_idx = -1
    for i in range(len(nums)):
        v = -1 if nums[i] == 0 else nums[i]
        running_sum += v
        if running_sum in d and _len < i - d[running_sum]:
            _len = i - d[running_sum]
            end_idx = i
        if running_sum not in d:
            d[running_sum] = i
    if end_idx != -1:
        return ((end_idx - _len + 1, end_idx))
    else:
        return "No sublist exists"
