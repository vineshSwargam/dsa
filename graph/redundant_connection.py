# Redundant Connection
# Medium
# Topics
# Company Tags
# Hints

# You are given a connected undirected graph with n nodes labeled from 1 to n. Initially, it contained no cycles and consisted of n-1 edges.

# We have now added one additional edge to the graph. The edge has two different vertices chosen from 1 to n, and was not an edge that previously existed in the graph.

# The graph is represented as an array edges of length n where edges[i] = [ai, bi] represents an edge between nodes ai and bi in the graph.

# Return an edge that can be removed so that the graph is still a connected non-cyclical graph. If there are multiple answers, return the edge that appears last in the input edges.




# Example 1:

# Input: edges = [[1,2],[1,3],[3,4],[2,4]]

# Output: [2,4]



# Example 2:

# Input: edges = [[1,2],[1,3],[1,4],[3,4],[4,5]]

# Output: [3,4]



# Constraints:

# n == edges.length
# 3 <= n <= 1000
# 1 <= edges[i][0] < edges[i][1] <= edges.length
# There are no repeated edges and no self-loops in the input.



# Topics

# Depth-First Search Breadth-First Search Union Find Graph Theory


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(V + E) time and O(V + E) space, where V is the number vertices and E is the number of edges in the graph.



# Hint 1

# There will be only one edge that creates the cycle in the given problem. Why? Because the graph is initially acyclic, and a cycle is formed only after adding one extra edge that was not present in the graph initially. Can you think of an algorithm that helps determine whether the current connecting edge forms a cycle? Perhaps a component-oriented algorithm?



# Hint 2

# We can use the Union-Find (DSU) algorithm to create the graph from the given edges. While connecting the edges, if we fail to connect any edge, it means this is the redundant edge, and we return it. How would you implement this?



# Hint 3

# We create an instance of the DSU object and traverse through the given edges. For each edge, we attempt to connect the nodes using the union function. If the union function returns false, indicating that the current edge forms a cycle, we immediately return that edge.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 66.7%


from typing import List
from collections import defaultdict
import random
import traceback


class Solution:
    def using_iter_dfs(self, edges):
        adj = defaultdict(set)

        def can_reach(x, y, adj):
            # print('Checking -', x, y)
            st = [x]
            visited = {x}

            while st:
                ch = st.pop()
                if ch == y:
                    return True

                for grc in adj[ch]:
                    if grc in visited: # cycle found
                        continue
                    visited.add(grc)
                    st.append((grc, ch))
            
            return False

        for p, c in edges:
            if can_reach(p, c, adj):
                return [p, c]
            adj[p].add(c)
            adj[c].add(p)



    def find_redundant_connection(self, edges: List[List[int]]) -> List[int]:
        return self.using_iter_dfs(edges)


sol = Solution()

# run from the repo root: python3 -m graph.redundant_connection
# (edges, expected). Nodes are 1..n and there are n edges: a tree plus one extra edge,
# which makes exactly one loop. The answer is the loop edge that comes last in the input.

N = 1000
line = [[i, i + 1] for i in range(1, N)]                         # 1-2-3-...-1000
# the line's ends joined at the end: one 1000-node loop, and the last edge closes it
big_loop = line + [[1, N]]
# the same 1000 edges in a shuffled order: every edge is on the loop, so the answer is
# simply whichever edge ends up last
rng = random.Random(7)
big_loop_shuffled = big_loop[:]
rng.shuffle(big_loop_shuffled)
# a short loop 998-999-1000 closed by an edge listed FIRST: the answer is the loop edge listed last
late_close = [[N - 2, N]] + line
# a short loop 1-2-3 near the start of a long line, closed by the very last edge
early_loop = line + [[1, 3]]
# star around node 1, plus [2,3] listed first: loop 1-2-3, and [1,3] is its last edge in the list
star = [[2, 3]] + [[1, i] for i in range(2, N + 1)]

tests = [
    ([[1,2],[1,3],[3,4],[2,4]], [2,4]),                     # example 1
    ([[1,2],[1,3],[1,4],[3,4],[4,5]], [3,4]),               # example 2
    ([[1,2],[1,3],[2,3]], [2,3]),                           # triangle
    ([[1,2],[2,3],[1,3],[3,4]], [1,3]),                     # the last edge [3,4] is NOT on the loop
    ([[1,2],[2,3],[3,4],[1,4],[1,5]], [1,4]),               # loop closes in the middle, one more edge after it
    ([[1,4],[3,4],[1,3],[1,2],[4,5]], [1,3]),               # loop 1-4-3: [1,3] is its last edge in the list
    ([[1,2],[3,4],[2,3],[4,5],[1,5]], [1,5]),               # [2,3] joins two nodes already seen, but they weren't connected yet
    ([[1,2],[2,3],[3,4],[4,5],[3,5]], [3,5]),               # the loop doesn't touch node 1
    ([[1,5],[2,5],[3,5],[4,5],[2,3]], [2,3]),               # star around node 5, extra edge between two leaves
    ([[2,3],[1,2],[3,4],[1,4],[4,5]], [1,4]),               # loop 1-2-3-4, edges not in node order
    (big_loop, [1, N]),                                     # max size, one 1000-node loop: deep recursion
    (big_loop_shuffled, big_loop_shuffled[-1]),             # max size, same loop shuffled: everything is on it, so the last edge
    (late_close, [N - 1, N]),                               # max size, loop 998-999-1000 closed by the FIRST edge
    (early_loop, [1, 3]),                                   # max size, loop 1-2-3 closed by the last edge
    (star, [1, 3]),                                         # max size, star with one extra edge listed first
]

def show(edges):
    return str(edges) if len(edges) <= 6 else f"[{len(edges)} edges]"

passed = 0
for edges, expected in tests:
    try:
        got = sol.find_redundant_connection([e[:] for e in edges])
        ok = list(got) == expected if isinstance(got, (list, tuple)) else False
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {show(edges)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
