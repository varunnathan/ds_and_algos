class Stack:
    def __init__(self, n):
        self.capacity = n
        self.arr = [None] * n
        self.top1 = -1
        self.top2 = n

    def push_first(self, data):
        if self.top1 + 1 == self.top2:
            print("Stack Overflow!")
            exit(-1)
        self.top1 += 1
        self.arr[self.top1] = data

    def push_second(self, data):
        if self.top1 + 1 == self.top2:
            print("Stack Overflow!")
            exit(-1)
        self.top2 -= 1
        self.arr[self.top2] = data

    def pop_first(self):
        if self.top1 == -1:
            print("Stack Underflow!")
            exit(-1)
        top = self.arr[self.top1]
        self.top1 -= 1
        return top

    def pop_second(self):
        if self.top2 == self.capacity:
            print("Stack Underflow!")
            exit(-1)
        top = self.arr[self.top2]
        self.top2 += 1
        return top


if __name__ == "__main__":
    arr_first = list(range(1, 6))
    arr_second = list(range(6, 11))
    stack = Stack(len(arr_first) + len(arr_second))

    print("pushing begins...")
    for i, first_item in enumerate(arr_first):
        second_item = arr_second[i]
        print(f'pushing {first_item} to I stack')
        stack.push_first(first_item)
        print(f'pushing {second_item} to II stack')
        stack.push_second(second_item)

    print('Popping element from the first stack:', stack.pop_first())
    print('Popping element from the second stack:', stack.pop_second())
