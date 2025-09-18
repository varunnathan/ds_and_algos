# Time: O(m+n); Memory: O(1)
def linear_merge_sort(nums1, nums2):
    if len(nums1) == 0:
        return

    # put all non-empty elements in the beginning
    k = 0
    for i in range(len(nums1)):
        if nums1[i]:
            nums1[k] = nums1[i]
            k += 1

    merge(nums1, nums2, k-1, len(nums2)-1)


def merge(x, y, m, n):
    k = m + n + 1
    while m >= 0 and n >= 0:
        if x[m] > y[n]:
            x[k] = x[m]
            m -= 1
            k -= 1
        else:
            x[k] = y[n]
            n -= 1
            k -= 1

    while n >= 0:
        x[k] = y[n]
        n -= 1
        k -= 1

    for i in range(len(y)):
        y[i] = 0