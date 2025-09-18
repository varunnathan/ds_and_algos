def quick_sort(arr, start, end):
    if start >= end:
        return

    pivot = partition(arr, start, end)

    quick_sort(arr, start, pivot - 1)

    quick_sort(arr, pivot + 1, end)


def partition(arr, start, end):
    pivot = arr[end]
    p_idx = start

    for i in range(start, end):
        if arr[i] <= pivot:
            arr[i], arr[p_idx] = arr[p_idx], arr[i]
            p_idx += 1

    arr[p_idx], arr[end] = arr[end], arr[p_idx]

    return p_idx


if __name__ == '__main__':
    a = [9, -3, 5, 2, 6, 8, -6, 1, 3]

    quick_sort(a, 0, len(a) - 1)

    # print the sorted list
    print(a)