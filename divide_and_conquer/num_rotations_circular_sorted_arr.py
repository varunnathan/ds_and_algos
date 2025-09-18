def num_rotations(nums):
    low, high = 0, len(nums)-1
    while low <= high:
        if nums[low] <= nums[high]:
            return low
        mid = (low + high) // 2
        _next = (mid + 1) % len(nums)
        _prev = (mid - 1 + len(nums)) % len(nums)
        if (nums[mid] <= nums[_next]) and (nums[mid] <= nums[_prev]):
            return mid
        elif nums[mid] <= nums[high]:
            high = mid - 1
        elif nums[mid] >= nums[low]:
            low = mid + 1
    return -1


if __name__ == '__main__':
    nums = [8, 9, 10, 1, 2, 3, 4, 5, 6, 7]
    print(f'The list is rotated {num_rotations(nums)} times')
