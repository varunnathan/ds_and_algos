def dutch_national_flag_problem(nums):
    start = mid = 0
    end = len(nums) - 1
    pivot = 1
    while mid <= end:
        if nums[mid] < pivot:
            # 0
            nums[start], nums[mid] = nums[mid], nums[start]
            start += 1
            mid += 1
        elif nums[mid] > pivot:
            # 2
            nums[end], nums[mid] = nums[mid], nums[end]
            end -= 1
        else:
            mid += 1
    return nums