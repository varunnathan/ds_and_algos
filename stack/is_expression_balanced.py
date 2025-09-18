from collections import deque


"""
Open: (, {, [
Close: ), }, ]
"""
# O(n) time and memory
def is_exp_balanced(s):
    if len(s) == 0 or len(s) % 2 == 1:
        return False
    d = {")": "(", "}": "{", "]": "["}
    stack = deque()
    for c in s:
        if c not in d:
            stack.append(c)
        else:
            if len(stack) == 0:
                return False
            else:
                c_s = stack.pop()
                if c_s != d[c]:
                    return False
    return len(stack) == 0


if __name__ == "__main__":
    for s in ["{[{}{}]}[()]", "{{}{}}", "[]{}()", '{()}[{}]']:
        print(s, "\t", is_exp_balanced(s))

    for s in ["{()}[)", "{(})"]:
        print(s, "\t", is_exp_balanced(s))
