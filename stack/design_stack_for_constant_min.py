from collections import deque

### Two stack approach
class Min_Stack:
    def __init__(self):
        self.main = deque()
        self.aux = deque()

    def push(self, data):
        self.main.append(data)
        if not self.aux or data <= self.aux[-1]:
            self.aux.append(data)

    def size(self):
        return len(self.main)

    def is_empty(self):
        return len(self.main) == 0

    def get_min(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        return self.aux[-1]

    def pop(self):
        if self.is_empty():
            print("Stack Underflow!!")
            exit(-1)
        top = self.main.pop()
        if top == self.aux[-1]:
            self.aux.pop()
        return top


### Single stack approach
"""
push(5) => [5]          # Min = 5
push(6) => [5, 6]       # Min = 5
push(4) => [5, 6, 3]            # Min = 4
pop() => If top >= min: return top else min. Update min = 2*current_min - top => [5, 6]         # Min = 5
"""


class Min_Stack_V2:
    def __init__(self):
        self.main = deque()
        self.min = None

    def size(self):
        return len(self.main)

    def is_empty(self):
        return len(self.main) == 0

    def get_min(self):
        return self.min

    def push(self, data):
        if not self.main or data > self.min:
            self.main.append(data)
            if self.min is None:
                self.min = data
        else:
            self.main.append(2 * data - self.min)
            self.min = data

    def pop(self):
        if self.is_empty():
            print('Stack Underflow!!!')
            exit(-1)
        top = self.main.pop()
        if top < self.min:
            self.min = 2 * self.min - top
            top = self.min
        return top


if __name__ == "__main__":
    s = Min_Stack_V2()

    for item in [6, 7, 5, 3]:
        s.push(item)
        print(s.get_min())

    print(s.pop())
    print(s.get_min())

    print(s.pop())
    print(s.get_min())
