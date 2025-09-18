### Building a Trie
## class is needed if and only if data needs to be stored at each node. O/W, Trie can be implemented using hashmaps
class TrieNode:
    def __init__(self):
        self.data = None
        self.children = {}


def build_trie(words):
    root = TrieNode()
    for word in words:
        curr = root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        ### at this point, we have a word added in Trie. We can add additional attributes to curr if needed
    return root
