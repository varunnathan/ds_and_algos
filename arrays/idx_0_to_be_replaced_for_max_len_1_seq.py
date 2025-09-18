def find_idx_zero(nums):
    count = 0
    prev_zero_idx = -1
    max_count = 0
    max_idx = -1
    for i in range(len(nums)):
        if nums[i]:
            count += 1
        else:
            count = i - prev_zero_idx
            prev_zero_idx = i

        if count > max_count:
            max_count = count
            max_idx = prev_zero_idx
    return max_idx