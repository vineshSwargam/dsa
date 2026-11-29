# Number of Connected Components in an Undirected Graph
# Medium
# Topics
# Company Tags
# Hints

# You have an undirected graph of n nodes labeled from 0 to n - 1. You are given an integer n and an array edges where edges[i] = [aᵢ, bᵢ] indicates that there is an edge between aᵢ and bᵢ in the graph.

# Return the number of connected components in the graph.




# Example 1:

# Input:
# n = 5, edges = [[0,1],[1,2],[3,4]]

# Output: 2



# Example 2:

# Input:
# n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]

# Output: 1



# Constraints:

# 1 <= n <= 2000
# 1 <= edges.length <= 5000
# edges[i].length == 2
# 0 <= aᵢ < n
# 0 <= bᵢ < n
# aᵢ != bᵢ
# There are no repeated edges.



# Topics

# Depth-First Search Breadth-First Search Union Find Graph Theory


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(V + E) time and O(V + E) space, where V is the number vertices and E is the number of edges in the graph.



# Hint 1

# Assume there are no edges initially, so we have n components, as there are that many nodes given. Now, we should add the given edges between the nodes. Can you think of an algorithm to add the edges between the nodes? Also, after adding an edge, how do you determine the number of components left?



# Hint 2

# We can use the Union-Find (DSU) algorithm to add the given edges. For simplicity, we use Union-Find by size, where we merge the smaller component into the larger one. The Union-Find algorithm inserts the edge only between two nodes from different components. It does not add the edge if the nodes are from the same component. How do you find the number of components after adding the edges? For example, consider that nodes 0 and 1 are not connected, so there are initially two components. After adding an edge between these nodes, they become part of the same component, leaving us with one component.



# Hint 3

# We create an object of the DSU and initialize the result variable res = n, which indicates that there are n components initially. We then iterate through the given edges. For each edge, we attempt to connect the nodes using the union function of the DSU. If the union is successful, we decrement res; otherwise, we continue. Finally, we return res as the number of components.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 65.9%

from collections import defaultdict

from typing import List
from collections import defaultdict, deque
import traceback


class Solution:
    def using_iter_dfs(self, n, edges):
        adj = defaultdict(list)

        for c, d in edges:
            adj[c].append(d)
            adj[d].append(c)

        visited = set()
        comps = 0

        for node in range(n):
            if node in visited:
                continue

            st = [node]
            visited.add(node)
            comps += 1
            
            while st:
                ch = st.pop()
                for grc in adj[ch]:
                    if grc in visited: # cycle
                        continue
                    visited.add(grc)
                    st.append(grc)

        return comps
    

    def count_components(self, n: int, edges: List[List[int]]) -> int:
        return self.using_iter_dfs(n, edges)


sol = Solution()

# run from the repo root: python3 -m graph.number_of_connected_components_in_an_undirected_graph
# (n, edges, expected). Edges go both ways: [0, 1] joins 0 and 1.
# A node that appears in no edge is a component on its own.

N = 2000
line_2000 = [[i, i + 1] for i in range(N - 1)]                               # 0-1-2-...-1999: one piece
line_2000_backwards = [[b, a] for a, b in reversed(line_2000)]                # same line, edges flipped and listed last-first
pairs_2000 = [[2 * i, 2 * i + 1] for i in range(N // 2)]                      # 0-1, 2-3, 4-5, ...: 1000 pieces
two_lines = [[i, i + 1] for i in range(999)] + [[i, i + 1] for i in range(1000, 1999)]   # 0..999 and 1000..1999
star_2000 = [[N - 1, i] for i in range(N - 1)]                                # node 1999 joined to everyone
dense_100 = [[a, b] for a in range(100) for b in range(a + 1, 100)]           # first 100 nodes all joined (4950 edges), 1900 alone

tests = [
    (5, [[0,1],[1,2],[3,4]], 2),                           # example 1
    (5, [[0,1],[1,2],[2,3],[3,4]], 1),                     # example 2
    (2, [[0,1]], 1),                                       # two nodes, one edge
    (2, [[1,0]], 1),                                       # same edge, written the other way round
    (3, [[0,1]], 2),                                       # node 2 is in no edge: it's a piece by itself
    (5, [[1,2]], 4),                                       # nodes 0, 3, 4 are each alone
    (4, [[0,1],[1,2],[2,0]], 2),                           # a loop is still one piece, plus node 3
    (6, [[0,1],[2,3],[4,5]], 3),                           # three separate pairs
    (4, [[0,1],[2,3],[0,3]], 1),                           # two pairs joined by the last edge
    (6, [[0,1],[2,3],[4,5],[1,2],[3,4]], 1),               # three pairs, later edges join them all
    (5, [[3,4],[1,2],[0,1],[2,3]], 1),                     # a line with edges in a shuffled order
    (5, [[0,1],[0,2],[0,3],[0,4]], 1),                     # star
    (7, [[0,1],[0,2],[3,4],[5,6],[6,4]], 2),               # {0,1,2} and {3,4,5,6}
    (N, line_2000, 1),                                     # max nodes, one long line: deep recursion
    (N, line_2000_backwards, 1),                           # max nodes, the same line listed backwards
    (N, [[0, 1]], N - 1),                                  # max nodes, one edge: 1999 pieces
    (N, pairs_2000, N // 2),                               # max nodes, 1000 separate pairs
    (N, two_lines, 2),                                     # max nodes, two long lines
    (N, star_2000, 1),                                     # max nodes, star around the last node
    (N, dense_100, 1901),                                  # 4950 edges in one group, 1900 nodes alone
]

def show(edges):
    return str(edges) if len(edges) <= 6 else f"[{len(edges)} edges]"

passed = 0
for n, edges, expected in tests:
    try:
        got = sol.count_components(n, [e[:] for e in edges])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  n={n}, {show(edges)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
