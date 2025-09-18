"""
Concept: Linear data structure which follows LIFO order. Items can be inserted or removed only from one end of it
Operations: push, pop, peek, number of items, is_empty and is_full
Implementation: using list, using linked list
"""
"""
### List
class Stack:
    def __init__(self, size):
        self.arr = [None] * size
        self.capacity = size
        self.top = -1

    # O(1)
    def is_full(self):
        return self.top + 1 == self.capacity

    # O(1)
    def is_empty(self):
        return self.top + 1 == 0

    # O(1)
    def push(self, val):
        if self.is_full():
            print("Stack Overflow!!")
            exit(-1)
        self.top += 1
        self.arr[self.top] = val

    # O(1)
    def pop(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        val = self.arr[self.top]
        self.top -= 1
        return val

    def peek(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        return self.arr[self.top]

    def size(self):
        return self.top + 1
        
        
if __name__ == '__main__':

    stack = Stack(3)

    stack.push(1)  # Inserting 1 in the stack
    stack.push(2)  # Inserting 2 in the stack

    print(stack.pop())  # removing the top element (2)
    print(stack.pop())  # removing the top element (1)

    stack.push(3)  # Inserting 3 in the stack

    print('Top element is', stack.peek())
    print('The stack size is', stack.size())

    print(stack.pop())  # removing the top element (3)

    # check if the stack is empty
    if stack.is_empty():
        print('The stack is empty')
    else:
        print('The stack is not empty')
"""

"""
### Deque
from collections import deque


if __name__ == '__main__':

    stack = deque()

    print('Inserting A')
    stack.append('A')

    print('Inserting B')
    stack.append('B')

    print('Inserting C')
    stack.append('C')

    print('Inserting D')
    stack.append('D')

    print(f"Top element is: {stack[-1]}")

    print(f"Removing {stack.pop()} from the stack")
    print(f"Removing {stack.pop()} from the stack")

    print(f"Size of the stack: {len(stack)}")

    print(f'Removing {stack.pop()} from the stack')
    print(f'Removing {stack.pop()} from the stack')

    # check if the stack is empty
    if len(stack) == 0:
        print('The stack is empty')
    else:
        print('The stack is not empty')
"""

"""
Linked List Implementation: It is better than array implementation as stack designed using linked list can grow or shrink as much as needed
Overflow is not possible unless memory is exhausted.
"""
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Stack:
    def __init__(self):
        self.top = None
        self.node_cnt = 0

    def size(self):
        return self.node_cnt

    def is_empty(self):
        return self.top == None

    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node
        self.node_cnt += 1

    def peek(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        return self.top.data

    def pop(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        data = self.top.data
        self.top = self.top.next
        return data


if __name__ == "__main__":
    stack = Stack()

    for item in range(1, 4):
        print(f"Inserting {item}")
        stack.push(item)

    print(f"Top element is {stack.peek()}")

    for _ in range(1, 4):
        print(f"Removing {stack.pop()}")

    if stack.is_empty():
        print("Stack is empty")
    else:
        print("Stack is not empty")


