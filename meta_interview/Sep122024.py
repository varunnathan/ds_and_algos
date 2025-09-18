"""
Input #
1: lina@yahoo.com, lina@gmail.com
2: zel@facebook.com
3: lina@gmail.com, lina_1@hotmail.com
4: lina_1@hotmail.com, varun@hotmail.com
5: zel@facebook.com
6: amelia@gmail.com
Output #
((1, 3, 4), (2, 5), (6))
"""

"""
inp = {1: ['lina@yahoo.com', 'lina@gmail.com'],
       2: ['zel@facebook.com'],
       3: ['lina@gmail.com', 'lina_1@hotmail.com'],
       4: ['lina_1@hotmail.com'],
       5: ['zel@facebook.com'],
       6: ['amelia@gmail.com']}
d = {1: {}, 2: {}}
{lina@yahoo.com: [1, 3], 'zel@facebook.com': [2, 5], 'lina_1@hotmail.com': [3, 4]}


1->3
3->4
2->5

g = {1: [3], 3: [4], 2: [5], 6: []}
ans = [[1,3,4], [2, 5], [6]]
"""
from collections import defaultdict


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.adj_lst = defaultdict(list)
        for u, v in edges:
            self.adj_lst[u].append(v)
            self.adj_lst[v].append(u)


def create_graph(inp):
    d_new = {}
    for k, v_lst in inp.items():
        for v in v_lst:
            if v not in d_new:
                d_new[v] = []
            d_new[v].append(k)
    edges = []
    for k, v in d_new.items():
        if len(v) > 1:
            edges.append(v)
    graph = Graph(len(inp), edges)
    return graph


def main(inp):
    graph = create_graph(inp)
    ans = []
    keys = list(inp.keys())
    visited = set()
    for k in keys:
        if k not in visited:
            visited.add(k)
            ans_tmp = []
            dfs(k, graph, visited, ans_tmp)
            ans.append(ans_tmp)
    return ans


def dfs(node, graph, visited, ans_tmp=[]):
    ans_tmp += [node]
    #ans_tmp += out[:]
    for child in graph.adj_lst[node]:
        if child not in visited:
            visited.add(child)
            dfs(child, graph, visited, ans_tmp)

"""
if __name__ == "__main__":
    inp = {1: ['lina@yahoo.com', 'lina@gmail.com'],
           2: ['zel@facebook.com'],
           3: ['lina@gmail.com', 'lina_1@hotmail.com'],
           4: ['lina_1@hotmail.com'],
           5: ['zel@facebook.com'],
           6: ['amelia@gmail.com']}
    print(main(inp))
"""



### g = {1: [3], 3: [1, 4], 2: [5], 4: [3], 5: [2], 6: []}
### expected out: [[1,3,4], [2,5], [6]]
"""
k in [1,2,3,4,5,6]

1: k=1
visited = {1}
dfs(1, graph, {1}, []):
    ans_tmp = [1]
    for child in [3]:
        dfs(3, graph, {1,3}, [1])



dfs(3, graph, {1,3}, [1]):
    ans_tmp = [1,3]
    for child in [1, 4]:
        visited = {1,3,4}
        dfs(4, graph, {1,3,4}, [1,3])



dfs(4, graph, {1,3,4}, [1,3]):
    ans_tmp = [1,3,4]
    for child in [3]:
        return
"""



















"""
{ 1, 2 }
=>
{
{},
{1, 2},
{1}
{2}
}

{ A, B, C }
=>
{
  { }
  { A }
  { B }
  { C }
  { A, B }
  { A, C }
  { B, C }
  { A, B, C }
}
"""
"""
"""

def create_set_helper(inp, i=0, tmp=[], ans=[]):
    if i >= len(inp):
        ans.append(tmp[:])
        return

    ans.append(tmp[:])

    for j in range(i, len(inp)):
        #tmp.append(inp[j])
        create_set_helper(inp, j+1, tmp + [inp[j]], ans)
        #tmp.pop()


def create_set(inp):
    ans = []
    create_set_helper(inp, 0, [], ans)
    return ans


if __name__ == "__main__":
    inp = [1, 2, 3, 4]
    ans = create_set(inp)
    print(ans)


"""
inp = {a, b, c}

C(inp, 0, {}, {}):
    ans = {{}}
    for j in [0, 1, 2]:
        tmp = {a}
        C(inp, 1, {a}, {{}})
        
C(inp, 1, {a}, {{}}):
    ans = {{}, {a}}
    for j in [1,2]:
        tmp = {a, b}
        C(inp, 2, {a, b}, {{}, {a}})
        
        
C(inp, 2, {a, b}, {{}, {a}}):
    ans = {{}, {a}, {a, b}}
    for j in [2]:
        tmp = {a, b, c}
        C(inp, 3, {a, b, c}, {{}, {a}, {a, b}})
        
        
C(inp, 3, {a, b, c}, {{}, {a}, {a, b}}):
    return
        
"""