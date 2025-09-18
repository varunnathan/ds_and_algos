def merge_sort(arr, aux, start, end):
    if start >= end:
        return

    mid = (start + end) // 2

    merge_sort(arr, aux, start, mid)

    merge_sort(arr, aux, mid + 1, end)

    merge(arr, aux, start, mid, end)


def merge(arr, aux, start, mid, end):
    i = start
    k = start
    j = mid + 1

    while i <= mid and j <= end:
        if arr[i] <= arr[j]:
            aux[k] = arr[i]
            i += 1
            k += 1
        else:
            aux[k] = arr[j]
            j += 1
            k += 1

    while i <= mid:
        aux[k] = arr[i]
        i += 1
        k += 1

    for i in range(start, end + 1):
        arr[i] = aux[i]


def is_sorted(arr):
    prev = arr[0]
    for i in range(1, len(arr)):
        if prev > arr[i]:
            print("Merge sort has failed")
            return False
        prev = arr[i]
    return True


if __name__ == '__main__':

    A = [12, 3, 18, 24, 0, 5, -2]
    aux = A.copy()

    # sort list `A` using auxiliary list `aux`
    merge_sort(A, aux, 0, len(A) - 1)

    if is_sorted(A):
        print(A)