### Pattern: Fast and slow Pointers
"""
1. AKA Hare & Tortoise approach
2. Key application:
a) Useful when dealing with cyclic linked list or arrays
b) The two pointers are bound to meet in a cyclic linked list
c) Problem for which this was used: finding a cycle in a linked list
"""
### Linked List Cycle
"""
Given the head of a Singly LinkedList, write a function to determine if the LinkedList has a cycle in it or not.

1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 3         (4)

# length of the cycle
slow = fast = 1
1. slow = 2; fast = 3
2. slow = 3; fast = 5
3. slow = 4; fast = 3
4. slow = 5; fast = 5

1. slow_c = 5; cl = 0
2. slow_c = 6; cl = 1
3. slow_c = 3; cl = 2
4. slow_c = 4; cl = 3
5. slow_c = 5; cl = 4


# start of the cycle
length = 4
1. p1 = 1; p2 = 5
2. p1 = 2; p2 = 6
3. p1 = 3; p2 = 3
"""
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

# O(N) time and O(1) space
def ll_has_cycle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        slow = slow.next

        if slow == fast:
            return True

    return False

# o(N) time and O(1) space
def ll_cycle_length(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        slow = slow.next

        if slow == fast:
            print('found cycle!!!')
            return calc_cycle_length(slow)

    return 0


def calc_cycle_length(slow):
    current = slow
    cycle_length = 0
    while True:
        current = current.next
        cycle_length += 1

        if current == slow:
            break

    return cycle_length


def get_ll_cycle_start(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        slow = slow.next

        if slow == fast:
            cycle_length = calc_cycle_length(slow)
            break

    return calc_cycle_start(head, cycle_length)


def calc_cycle_start(head, cycle_length):
    ptr1 = head
    ptr2 = head

    while cycle_length > 0:
        ptr2 = ptr2.next
        cycle_length -= 1

    while ptr1 != ptr2:
        ptr1 = ptr1.next
        ptr2 = ptr2.next

    return ptr1.value


def create_ll():
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)
    head.next.next.next.next.next = Node(6)
    return head


def create_ll_palindrome():
    head = Node(2)
    head.next = Node(4)
    head.next.next = Node(6)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(2)
    return head


# O(logN) time and O(1) space
def is_happy_number(num):
    slow = num
    fast = num

    while True:
        slow = find_square_num(slow)
        fast = find_square_num(find_square_num(fast))

        if slow == fast:
            break

    return slow == 1


def find_square_num(num):
    total = 0
    while num > 0:
        digit = num % 10
        total += digit * digit
        num = num // 10
    return total

# O(N) time and O(1) space
def find_middle_ll(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    return slow


### Is linked list a palindrome
"""
Algorithm with O(N) time and O(1) space:
1. Find middle node
2. Reverse second half
3. Compare first half and reversed second half
4. Reverse the reversed second half
"""
def reverse(head):
    prev = None
    while head is not None:
        _next = head.next
        head.next = prev
        prev = head
        head = _next
    return prev

# O(N) time and O(1) space
def is_ll_palindrome(head):
    # find middle node
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    # slow points to the middle node
    # reverse the second half
    head_second_half = reverse(slow)
    copy_head_second_half = head_second_half

    # compare first and second halves
    while head is not None and head_second_half is not None:
        if head.value != head_second_half.value:
            break

        head = head.next
        head_second_half = head_second_half.next

    reverse(copy_head_second_half)

    if head is None or head_second_half is None:
        return True

    return False


### Rearrange a linked list
"""
Given the head of a Singly LinkedList, write a method to modify the LinkedList such that the nodes from 
the second half of the LinkedList are inserted alternately to the nodes from the first half in reverse order. 
So if the LinkedList has nodes 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> null, 
your method should return 1 -> 6 -> 2 -> 5 -> 3 -> 4 -> null.

Your algorithm should not use any extra space and the input LinkedList should be modified in-place.
"""
def print_ll(head):
    current = head
    out = []
    while current is not None:
        out.append(str(current.value))
        current = current.next
    return "->".join(out)


def reorder(head):
    if head is None or head.next is None:
        return head

    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    head_second_half = reverse(slow)
    head_first_half = head

    print(print_ll(head_first_half))
    print(print_ll(head_second_half))

    while head_first_half is not None and head_second_half is not None:
        tmp = head_first_half.next
        head_first_half.next = head_second_half
        head_first_half = tmp

        tmp = head_second_half.next
        head_second_half.next = head_first_half
        head_second_half = tmp

    if head_first_half is not None:
        head_first_half.next = None

    return head


### cycle in a circular array
"""
arr = [1, 2, -1, 2, 2]
start=0: 0 -> 1 -> 3 -> 2 -> 4 -> 1 -> 2 -> 4 -> 3
start=1; 1 -> 2 -> 4 -> 3 -> 0 -> 2
start=2; 2 -> 3 -> 0 -> 4 -> 1 -> 3
start=3; 3 -> 4 -> 1 -> 0 -> 2 -> 4
start=4; 4 -> 0 -> 2 -> 1 -> 3 -> 0

Algorithm:
1. For each item in the array, check if there's cycle using the two-pointer approach
2. While calculating the next index, check if the direction changes or if it's a one element cycle
"""
def is_cycle_array(arr):
    if len(arr) <= 1:
        return False

    for i in range(len(arr)):
        is_forward = arr[i] >= 0
        slow = i
        fast = i

        while True:
            slow = get_next_idx(arr, is_forward, slow)
            fast = get_next_idx(arr, is_forward, fast)

            if fast != -1:
                fast = get_next_idx(arr, is_forward, fast)

            if slow == -1 or fast == -1 or slow == fast:
                break

        if slow != -1 and slow == fast:
            return True

        return False


def get_next_idx(arr, is_forward, idx):
    direction = arr[idx] >= 0

    if direction != is_forward:
        return -1

    new_idx = (idx + arr[idx]) % len(arr)
    if new_idx < 0:
        new_idx += len(arr)

    if new_idx == idx:
        new_idx = -1

    return new_idx


if __name__ == "__main__":
    """
    head = create_ll()

    print(f'Linked List I has cycle: {ll_has_cycle(head)}')
    print(f'cycle length of Linked List I: {ll_cycle_length(head)}')

    head.next.next.next.next.next.next = head.next.next
    print(f'Linked List II has cycle: {ll_has_cycle(head)}')
    print(f'cycle length of Linked List II: {ll_cycle_length(head)}')
    print(f"cycle start of Linked List II: {get_ll_cycle_start(head)}")

    head.next.next.next.next.next.next = head.next.next.next
    print(f'Linked List III has cycle: {ll_has_cycle(head)}')
    print(f'cycle length of Linked List III: {ll_cycle_length(head)}')
    print(f"cycle start of Linked List III: {get_ll_cycle_start(head)}")
    """
    """
    for x in [23, 12, 19, 2]:
        print(f"Is {x} happy number: {is_happy_number(x)}")
    """

    """
    head = create_ll_palindrome()
    print(f'Is LL I a palindrome: {is_ll_palindrome(head)}')

    #head.next.next.next.next.next = Node(2)
    #print(f'Is LL II a palindrome: {is_ll_palindrome(head)}')


    print("Linked List")
    out = []
    while head is not None:
        out.append(str(head.value))
        head = head.next
    print("->".join(out))
    """

    head = create_ll()
    print(f"Before Reordering: {print_ll(head)}")
    print(f"After Reordering: {print_ll(reorder(head))}")



