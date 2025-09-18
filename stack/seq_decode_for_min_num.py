"""
Min sequence:
IIDDIDID => [1,2,5,4,3,7,6,9,8]
IDIDII => [1,3,2,5,4,6,7]
DDDD => [5,4,3,2,1]
IIII => [1,2,3,4,5]
"""

"""
Max sequence:
[9,8,7,6,5,4,3,2,1]
[9,8,7] => 7,8,9
[6] => 7,8,9,6
[5, 4] => 7,8,9,6,4,5
[3,2] => 7,8,9,6,4,5,2,3
7,8,9,6,4,5,2,3,1
IIDDIDID => []
IDIDII => [1,3,2,5,4,6,7]
DDDD => [5,4,3,2,1]
IIII => [1,2,3,4,5]
"""

from collections import deque

# O(n) time and memory
def decode_min_seq(s):
    if not s:
        return s

    stack = deque()
    res = ''
    for i in range(len(s) + 1):
        stack.append(str(i+1))

        if i == len(s) or s[i] == 'I':
            while stack:
                res += stack.pop()
    return res


if __name__ == "__main__":
    for s in ["IIDDIDID", "IDIDII", "DDDD", "IIII"]:
        print(s, decode_min_seq(s))
