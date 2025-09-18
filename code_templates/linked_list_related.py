class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


### fast and slow pointer
def fn(head):
    slow = fast = head
    ans = 0
    while fast and fast.next:
        # do something
        slow = slow.next
        fast = fast.next.next
    return ans


### reversing a linked list
# 1 -> 2 -> 3: 3 -> 2 -> 1
def fn(head):
    curr = head
    prev = None
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev