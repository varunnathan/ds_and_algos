from collections import deque


# O(n) time and memory
def eval_exp(s):
    if not s:
        exit(-1)

    stack = deque()
    for c in s:
        if c.isdigit():
            stack.append(int(c))
        else:
            c2 = stack.pop()
            c1 = stack.pop()
            if c == "/":
                stack.append(c1 // c2)
            elif c == "*":
                stack.append(c1 * c2)
            elif c == "+":
                stack.append(c1 + c2)
            elif c == "-":
                stack.append(c1 - c2)
    return stack.pop()


if __name__ == "__main__":
    for s in ["82/", "138*+", "545*+5/", ""]:
        print(s, "\t", eval_exp(s))