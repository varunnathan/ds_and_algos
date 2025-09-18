"""
Heap data structure:
1. Can be used to implement priority queue which is an abstract data type
2. Operations:
a) Push: O(logn)
b) top or peek: O(1)
c) pop: O(logn)
3. Properties of binary heap:
a) structural property: nodes are filled from left to right. Every layer is complete except possibly the deepest layer
b) heap property: parent of every node is >= or <= node
4. Binary heaps have the smallest possible height of logn where n-number of heap nodes
5. If i is the index of the current node:
Parent(i) = floor((i-1) / 2)
left_child(i) = 2 * i + 1
right_child(i) = 2 * i + 2
MinHeap: A[Parent(i)] <= A[i]
MaxHeap: A[Parent(i)] >= A[i]
6. Heapify operation:
a) heapify-up: useful for push operation
b) heapify-down: useful for pop operation
"""

