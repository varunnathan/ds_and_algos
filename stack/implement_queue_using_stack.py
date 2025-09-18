"""
s = [1,2,3,4,5]
dequeue(s) => top = 5; item = dequeue([1,2,3,4]) = 1; s = [2,3,4,5]; return 1
dequeue([1,2,3,4]) => top = 4; item = dequeue([1,2,3]) = 1; s = [2,3,4]; return 1
dequeue([1,2,3]) => top = 3; item = dequeue([1,2]) = 1; s = [2, 3]; return 1
dequeue([1,2]) => top = 2; item = dequeue([1]) = 1; s = [2]; return 1
dequeue([1]) => top = 1; return 1
"""
from collections import deque


class Queue:
    def __init__(self):
        self.stack = deque()

    def enqueue(self, data):
        self.stack.append(data)

    def dequeue(self):
        if not self.stack:
            print("Underflow!!!")
            exit(-1)
        top = self.stack.pop()
        if not self.stack:
            return top
        item = self.dequeue()
        self.stack.append(top)
        return item


if __name__ == '__main__':

    keys = [1, 2, 3, 4, 5]
    q = Queue()

    # insert the above keys into the queue
    for key in keys:
        q.enqueue(key)

    print(q.dequeue())  # print 1
    print(q.dequeue())  # print 2