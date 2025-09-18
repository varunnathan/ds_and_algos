"""
q1 = [2,1]
q2 = []
=> q2 = [1, 2] => q1 = [3] => q1 = [3, 2, 1]
"""
from collections import deque


### Two queue approach
class Stack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, data):
        while self.q1:
            self.q2.append(self.q1.pop())

        self.q1.append(data)

        while self.q2:
            self.q1.append(self.q2.pop())

    def pop(self):
        if not self.q1:
            print("Stack Underflow!!!")
            exit(-1)
        return self.q1.popleft()