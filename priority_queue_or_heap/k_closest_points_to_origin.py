# K Closest Points to Origin
# Medium
# Topics
# Company Tags
# Hints

# You are given an 2-D array points where points[i] = [xi, yi] represents the coordinates of a point on an X-Y axis plane. You are also given an integer k.

# Return the k closest points to the origin (0, 0).

# The distance between two points is defined as the Euclidean distance (sqrt((x1 - x2)^2 + (y1 - y2)^2)).

# You may return the answer in any order. The answer is guaranteed to be unique(except for the order in which the points are returned.)




# Example 1:

# Input: points = [[0,2],[2,2]], k = 1

# Output: [[0,2]]

# Explanation : The distance between (0, 2) and the origin (0, 0) is 2. The distance between (2, 2) and the origin is sqrt(2^2 + 2^2) = 2.82842. So the closest point to the origin is (0, 2).




# Example 2:

# Input: points = [[0,2],[2,0],[2,2]], k = 2

# Output: [[0,2],[2,0]]

# Explanation: The output [2,0],[0,2] would also be accepted.




# Constraints:

# 1 <= k <= points.length <= 1000
# -100 <= points[i][0], points[i][1] <= 100



# Topics

# Array Math Divide and Conquer Geometry Sorting Heap (Priority Queue) Quickselect


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(nlogk) time and O(k) space, where n is the size of the input array, and k is the number of points to be returned.



# Hint 1

# A naive solution would be to sort the array in ascending order based on the distances of the points from the origin (0, 0) and return the first k points. This would take O(nlogn) time. Can you think of a better way? Perhaps you could use a data structure that maintains only k points and allows efficient insertion and removal.



# Hint 2

# We can use a Max-Heap that keeps the maximum element at its top and allows retrieval in O(1) time. This data structure is ideal because we need to return the k closest points to the origin. By maintaining only k points in the heap, we can efficiently remove the farthest point when the size exceeds k. How would you implement this?



# Hint 3

# We initialize a Max-Heap that orders points based on their distances from the origin. Starting with an empty heap, we iterate through the array of points, inserting each point into the heap. If the size of the heap exceeds k, we remove the farthest point (the maximum element in the heap). After completing the iteration, the heap will contain the k closest points to the origin. Finally, we convert the heap into an array and return it.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 71.9%


from typing import List
import heapq
import random
import traceback
from math import sqrt


class Solution:
    # (sqrt((x1 - x2)^2 + (y1 - y2)^2))
    def using_heap(self, points, k):
        heap = [ (-sqrt(pow(x, 2) + pow(y, 2)), x, y) for x, y in points ]
        heapq.heapify(heap)

        while len(heap) > k:
            heapq.heappop(heap)
        
        return [ (a,b) for d, a, b in heap]
        
    def k_closest(self, points: List[List[int]], k: int) -> List[List[int]]:
        return self.using_heap(points, k)


sol = Solution()

# run from the repo root: python3 -m priority_queue_or_heap.k_closest_points_to_origin
# (points, k, expected). The points can come back in any order.

# 1000 points: every point with x and y from -15 to 15 (961 points) plus 39 far-away points,
# shuffled. The 81 points with x² + y² <= 25 are the closest; the next distance (26) is further.
rng = random.Random(5)
grid = [[x, y] for x in range(-15, 16) for y in range(-15, 16)]
far = [[100, -100 + i] for i in range(39)]
big = grid + far
rng.shuffle(big)
circle = [[x, y] for x, y in grid if x * x + y * y <= 25]

tests = [
    ([[0,2],[2,2]], 1, [[0,2]]),                                # example 1
    ([[0,2],[2,0],[2,2]], 2, [[0,2],[2,0]]),                    # example 2
    ([[3,3],[5,-1],[-2,4]], 2, [[3,3],[-2,4]]),                 # LeetCode's example
    ([[1,3],[-2,2]], 1, [[-2,2]]),                              # LeetCode's other example
    ([[5,5]], 1, [[5,5]]),                                      # one point
    ([[1,1],[2,2],[3,3]], 3, [[1,1],[2,2],[3,3]]),              # k = every point
    ([[-1,-1],[3,3],[-2,0]], 1, [[-1,-1]]),                     # negative coordinates
    ([[0,0],[1,1]], 1, [[0,0]]),                                # the origin itself
    ([[3,0],[2,2]], 1, [[2,2]]),                                # 2²+2² = 8 beats 3²+0² = 9 (|x|+|y| would say the opposite)
    ([[0,-3],[2,2]], 1, [[2,2]]),                               # same idea with a negative coordinate
    ([[1,1],[1,1],[5,5]], 2, [[1,1],[1,1]]),                    # the same point twice
    ([[1,0],[0,1],[-1,0],[3,3]], 3, [[1,0],[0,1],[-1,0]]),      # three points at the same distance, all inside the answer
    ([[100,100],[-100,-100],[1,-1]], 1, [[1,-1]]),              # coordinate limits
    ([[10,10],[-10,-10],[0,14],[1,1]], 2, [[1,1],[0,14]]),      # 0²+14² = 196 beats 10²+10² = 200
    (big, 81, circle),                                          # 1000 points: the 81 inside the circle of radius 5
    (big, 1, [[0,0]]),                                          # 1000 points, k = 1
    (big, 1000, big),                                           # 1000 points, k = all of them
]

def show(pts):
    return str(pts) if len(pts) <= 6 else f"[{len(pts)} points]"

def normal(pts):
    return sorted(tuple(p) for p in pts)

passed = 0
for points, k, expected in tests:
    why = ""
    try:
        got = sol.k_closest([p[:] for p in points], k)
        ok = isinstance(got, list) and normal(got) == normal(expected)
        if isinstance(got, list) and not ok:
            g, e = normal(got), normal(expected)
            extra = [p for p in g if p not in e][:5]
            missing = [p for p in e if p not in g][:5]
            why = f"  got {len(got)} points" + (f", extra {extra}" if extra else "") + (f", missing {missing}" if missing else "")
        shown = show(got) if isinstance(got, list) else got
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        ok, shown = False, f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})'
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {show(points)}, k={k} -> {shown}" + ("" if ok else f"  expected {show(expected)}{why}"))

print(f"{passed}/{len(tests)} passed")
