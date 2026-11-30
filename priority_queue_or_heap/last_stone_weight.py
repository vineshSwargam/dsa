# Last Stone Weight
# Easy
# Topics
# Company Tags
# Hints

# You are given an array of integers stones where stones[i] represents the weight of the ith stone.

# We want to run a simulation on the stones as follows:

# At each step we choose the two heaviest stones, with weight x and y and smash them togethers
# If x == y, both stones are destroyed
# If x < y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.

# Continue the simulation until there is no more than one stone remaining.

# Return the weight of the last remaining stone or return 0 if none remain.

# Example 1:

# Input: stones = [2,3,6,2,4]

# Output: 1

# Explanation:
# We smash 6 and 4 and are left with a 2, so the array becomes [2,3,2,2].
# We smash 3 and 2 and are left with a 1, so the array becomes [1,2,2].
# We smash 2 and 2, so the array becomes [1].

# Example 2:

# Input: stones = [1,2]

# Output: 1

# Constraints:

# 1 <= stones.length <= 20
# 1 <= stones[i] <= 100



# Topics

# Array Heap (Priority Queue)


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(nlogn) time and O(n) space, where n is the size of the input array.



# Hint 1

# A naive solution would involve simulating the process by sorting the array at each step and processing the top 2 heaviest stones, resulting in an O(n * nlogn) time complexity. Can you think of a better way? Consider using a data structure that efficiently supports insertion and removal of elements and maintain the sorted order.



# Hint 2

# We can use a Max-Heap, which allows us to retrieve the maximum element in O(1) time. We initially insert all the weights into the Max-Heap, which takes O(logn) time per insertion. We then simulate the process until only one or no element remains in the Max-Heap. At each step, we pop two elements from the Max-Heap which takes O(logn) time. If they are equal, we do not insert anything back into the heap and continue. Otherwise, we insert the difference of the two elements back into the heap.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 59.9%

# You are given an array of integers stones where stones[i] represents the weight of the ith stone.

# We want to run a simulation on the stones as follows:

# At each step we choose the two heaviest stones, with weight x and y and smash them togethers
# If x == y, both stones are destroyed
# If x < y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.

# Continue the simulation until there is no more than one stone remaining.

# Return the weight of the last remaining stone or return 0 if none remain.

# Example 1:

# Input: stones = [2,3,6,2,4]

# Output: 1

# Explanation:
# We smash 6 and 4 and are left with a 2, so the array becomes [2,3,2,2].
# We smash 3 and 2 and are left with a 1, so the array becomes [1,2,2].
# We smash 2 and 2, so the array becomes [1].

from typing import List
import heapq
import traceback


class Solution:
    def using_heap(self, stones):
        heap = []
        heapq.heapify(heap)
        for st in stones:
            heapq.heappush(heap, -st)

        while len(heap) > 1:
            x = -heapq.heappop(heap)
            y = -heapq.heappop(heap)

            if x == y:
                continue

            heapq.heappush(heap, -(x-y))

        if len(heap):
            return -heap[0]
        
        return 0


    def last_stone_weight(self, stones: List[int]) -> int:
        return self.using_heap(stones)


sol = Solution()

# run from the repo root: python3 -m priority_queue_or_heap.last_stone_weight
# (stones, expected)

tests = [
    ([2,3,6,2,4], 1),                       # example 1
    ([1,2], 1),                             # example 2
    ([1], 1),                               # one stone: nothing to smash
    ([5], 5),                               # one stone
    ([2,2], 0),                             # equal stones destroy each other: nothing left
    ([1,1,1,1], 0),                         # all pairs cancel
    ([7,7,7], 7),                           # two cancel, one is left
    ([1,3], 2),                             # one smash
    ([2,7,4,1,8,1], 1),                     # the classic LeetCode example
    ([9,8,7], 6),                           # 9-8 leaves 1, which is now the SMALLEST stone: 7-1 = 6
    ([10,1,2], 7),                          # 10-2 leaves 8, still the heaviest: 8-1 = 7
    ([20,5,6,7], 2),                        # 20-7 = 13 must go back in and be smashed again: 13-6, then 7-5
    ([10,4,2,10], 2),                       # the two 10s cancel first
    ([9,3,2,10], 0),                        # 10-9, 3-2, then 1-1
    ([31,26,33,21,40], 9),                  # unsorted, all different
    ([8,7,6,5,4,3,2,1], 0),                 # sorted largest first
    ([1,2,3,4,5,6,7,8], 0),                 # sorted smallest first
    ([100] * 20, 0),                        # max count, all equal
    ([100] * 19 + [1], 99),                 # 19 hundreds: one 100 is left, then 100-1
    ([100] + [1] * 19, 81),                 # one big stone worn down by 19 ones
    ([100, 99] + [1] * 18, 1),              # 100-99 = 1, then 19 ones cancel in pairs
    (list(range(1, 21)), 0),                # 1..20
]

passed = 0
for stones, expected in tests:
    try:
        got = sol.last_stone_weight(stones[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {stones} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
