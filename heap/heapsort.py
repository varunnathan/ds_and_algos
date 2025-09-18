## In-Place algorithm

# O(n) time
def heapify(arr, i, n):
    """
    recursively call heapify down starting from the last node
    """
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, largest, n)

# O(logn) time
def pop(arr, n):
    if n <= 0:
        return -1

    top = arr[0]

    arr[0] = arr[n-1]

    heapify(arr, 0, n-1)

    return top

# O(nlogn) time. But it is slower than other O(nlogn) algorithms like quicksort and mergesort
def heap_sort(arr):
    n = len(arr)

    # heapify
    i = (n - 2) // 2
    while i >= 0:
        heapify(arr, i, n)
        i -= 1

    # pop
    while n > 0:
        arr[n - 1] = pop(arr, n)
        n -= 1


if __name__ == '__main__':
    A = [6, 4, 7, 1, 9, -2]

    # perform heapsort on the list
    heap_sort(A)

    # print the sorted list
    print(A)
