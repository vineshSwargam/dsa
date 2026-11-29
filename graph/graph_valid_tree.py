# Graph Valid Tree
# Medium
# Topics
# Company Tags
# Hints

# Given n nodes labeled from 0 to n - 1 and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree.




# Example 1:

# Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]

# Output: true



# Example 2:

# Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]

# Output: false



# Note:

# You can assume that no duplicate edges will appear in edges. Since all edges are undirected, [0, 1] is the same as [1, 0] and thus will not appear together in edges.



# Constraints:

# 1 <= n <= 2000
# 0 <= edges.length <= 5000
# edges[i].length == 2
# 0 <= a_i, b_i < n
# a_i != b_i
# There are no self-loops or repeated edges.



# Topics

# Depth-First Search Breadth-First Search Union Find Graph


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(V + E) time and O(V + E) space, where V is the number vertices and E is the number of edges in the graph.



# Hint 1

# According to the definition of a tree, a tree is an undirected graph with no cycles, all the nodes are connected as one component, and any two nodes have exactly one path. Can you think of a recursive algorithm to detect a cycle in the given graph and ensure it is a tree?



# Hint 2

# We can use the Depth First Search (DFS) algorithm to detect a cycle in the graph. Since a tree has only one component, we can start the DFS from any node, say node 0. During the traversal, we recursively visit its neighbors (children). If we encounter any already visited node that is not the parent of the current node, we return false as it indicates a cycle. How would you implement this?



# Hint 3

# We start DFS from node 0, assuming -1 as its parent. We initialize a hash set visit to track the visited nodes in the graph. During the DFS, we first check if the current node is already in visit. If it is, we return false, detecting a cycle. Otherwise, we mark the node as visited and perform DFS on its neighbors, skipping the parent node to avoid revisiting it. After all DFS calls, if we have visited all nodes, we return true, as the graph is connected. Otherwise, we return false because a tree must contain all nodes.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 53.5%


from typing import List
import traceback
from collections import deque, defaultdict


class Solution:
    def using_iter_dfs(self, n, edges):
        if not edges:
            if n <= 1:
                return True
            else:
                return False

        if n-1 != len(edges): # fewer means not one component, greater means cycles
            return False

        adj = defaultdict(list)

        for p, c in edges:
            adj[p].append(c)
            adj[c].append(p)

        # print(adj)
        
        st = [(0, -1)]
        visited = {0}

        # [1,2], [0,1]
        # {1: [2, 0], 2: [1], 0: [1]}
        while st:
            node, par = st.pop() # node, parent
            
            for nbr in adj[node]:
                if nbr == par:
                    continue

                if nbr in visited: # cycle detected
                    return False
            
                visited.add(nbr)
                st.append((nbr, node))
                nodes += 1
        
        return len(visited) == n

    def valid_tree(self, n: int, edges: List[List[int]]) -> bool:
        return self.using_iter_dfs(n, edges)


sol = Solution()

# run from the repo root: python3 -m graph.graph_valid_tree
# (n, edges, expected). Edges go both ways: [0, 1] joins 0 and 1.
# A valid tree: every node is connected, and there is no loop.

N = 2000
line_2000 = [[i, i + 1] for i in range(N - 1)]                      # 0-1-2-...-1999
line_closed = line_2000 + [[N - 1, 0]]                               # the same line with its ends joined: a loop
line_broken = line_2000[:1000] + line_2000[1001:]                    # one edge missing: two pieces
star_2000 = [[0, i] for i in range(1, N)]                            # node 0 joined to everyone
binary_2000 = [[(i - 1) // 2, i] for i in range(1, N)]               # each node i hangs under (i - 1) // 2
# 1999 edges (exactly n - 1), but nodes 0..1998 form one big loop and node 1999 is left alone
loop_plus_alone = [[i, i + 1] for i in range(N - 2)] + [[N - 2, 0]]
# 100 nodes, every pair joined: 4950 edges, loops everywhere
complete_100 = [[a, b] for a in range(100) for b in range(a + 1, 100)]

tests = [
    (5, [[0,1],[0,2],[0,3],[1,4]], True),                  # example 1
    (5, [[0,1],[1,2],[2,3],[1,3],[1,4]], False),           # example 2: 1-2-3 is a loop
    (1, [], True),                                         # one node on its own is a tree
    (2, [], False),                                        # two nodes, not joined
    (2, [[0,1]], True),                                    # two nodes, one edge
    (2, [[1,0]], True),                                    # same edge, written the other way round
    (3, [[0,1]], False),                                   # node 2 is left out
    (3, [[0,1],[1,2],[2,0]], False),                       # triangle: a loop
    (4, [[0,1],[1,2],[2,3]], True),                        # a straight line
    (4, [[3,2],[2,1],[1,0]], True),                        # the same line, edges listed backwards
    (5, [[0,1],[0,2],[0,3],[0,4]], True),                  # star

    (3, [[1,2],[0,1]], True),                              # 0-1-2, but the edge to 0 comes last
    (3, [[0,1],[2,0]], True),                              # 1-0-2, the second edge is written 2 -> 0
    (4, [[0,1],[2,3],[1,2]], True),                        # a line whose middle edge is listed last
    (5, [[3,4],[1,2],[0,1],[2,3]], True),                  # a line with edges in a shuffled order

    (4, [[0,1],[2,3]], False),                             # two separate pieces
    (4, [[0,1],[1,2],[2,0]], False),                       # 3 edges for 4 nodes (looks right) but a loop and node 3 alone
    (5, [[0,1],[1,2],[2,0],[3,4]], False),                 # 4 edges for 5 nodes, but a loop and two pieces
    (4, [[0,1],[0,2],[0,3],[1,2]], False),                 # one edge too many
    (6, [[0,1],[0,2],[1,3],[1,4],[2,5]], True),            # a branching tree
    (6, [[0,1],[0,2],[1,3],[1,4],[2,5],[4,5]], False),     # the same tree with one extra edge across it
    (N, line_2000, True),                                  # max nodes, one long line: deep recursion
    (N, line_closed, False),                               # max nodes, the line's ends joined
    (N, line_broken, False),                               # max nodes, one edge missing
    (N, star_2000, True),                                  # max nodes, star
    (N, binary_2000, True),                                # max nodes, branching tree
    (N, loop_plus_alone, False),                           # n - 1 edges, but a big loop and one node alone
    (100, complete_100, False),                            # 4950 edges, everything joined to everything
]

def show(edges):
    return str(edges) if len(edges) <= 6 else f"[{len(edges)} edges]"

passed = 0
for n, edges, expected in tests:
    try:
        got = sol.valid_tree(n, [e[:] for e in edges])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  n={n}, {show(edges)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
