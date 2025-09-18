### What is a heap
"""
1. A complete binary tree data structure
2. Satisfies heap property
3. Used to implement priority queue
4. Types of heap: Min heap, Max heap
5. Heap operations:
a) Insert
b) Extract Min / Max
c) heapify: Converts an arbitrary binary tree into a heap
6. Applications:
a) Heapsort
b) Used in graph algos like Dijkstra's algorithm and Prim's algorithm for finding the shortest paths and min spanning trees
"""
import heapq


### find top k elements with heap
def fn(arr, k):
    heap = []
    for num in arr:
        heapq.heappush(heap, (CRITERIA, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for num in heap]
