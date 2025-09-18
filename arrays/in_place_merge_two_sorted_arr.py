# Time: O(m*n); Memory: no extra space
def in_place_merge(nums1, nums2):
    m = len(nums1)
    n = len(nums2)
    for i in range(m):
        if nums1[i] < nums2[0]:
            continue
        else:
            nums1[i], nums2[0] = nums2[0], nums1[i]
            # sort nums2
            first = nums2[0]
            j = 1
            while j < n and nums2[j] < first:
                nums2[j-1] = nums2[j]
                j += 1
            nums2[j-1] = first