from heapq import heapify, heappush, heappop


class Node:
    def __init__(self, ch, freq, left=None, right=None):
        self.ch = ch
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def encode(root, s, huffman_code):
    if root is None:
        return

    if root.left is None and root.right is None:
        huffman_code[root.ch] = s if len(s) > 0 else '1'

    encode(root.left, s + '0', huffman_code)
    encode(root.right, s + '1', huffman_code)


def decode(root, index, s):
    if root is None:
        return index

    if root.left is None and root.right is None:
        print(root.ch, end='')
        return index

    index += 1
    root = root.left if s[index] == '0' else root.right
    return decode(root, index, s)

# Time: O(nlogn) where n - total # characters
def huffman_encoding(text):
    if len(text) == 0:
        return

    freq = {i: text.count(i) for i in set(text)}
    pq = [Node(k, v) for k, v in freq.items()]
    heapify(pq)

    # build huffman tree
    while len(pq) > 1:
        left = heappop(pq)
        right = heappop(pq)
        total = left.freq + right.freq
        heappush(pq, Node(None, total, left, right))

    root = pq[0]

    # create encoding for text with huffman tree
    huffman_code = {}
    encode(root, "", huffman_code)

    s = ""
    for ch in text:
        s += huffman_code[ch]

    print('The encoded string is:', s)
    print('The decoded string is:', end=' ')

    if root.left is None and root.right is None:
        while root.freq > 0:
            print(root.ch, end='')
            root.freq -= 1
    else:
        index = -1
        while index < len(s) - 1:
            index = decode(root, index, s)


if __name__ == '__main__':
    text = 'Huffman coding is a data compression algorithm.'
    huffman_encoding(text)