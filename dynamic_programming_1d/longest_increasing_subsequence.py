# Longest Increasing Subsequence
# Medium
# Topics
# Company Tags
# Hints

# Given an integer array nums, return the length of the longest strictly increasing subsequence.

# A subsequence is a sequence that can be derived from the given sequence by deleting some or no elements without changing the relative order of the remaining characters.

# For example, "cat" is a subsequence of "crabt".

# Example 1:

# Input: nums = [9,1,4,2,3,3,7]

# Output: 4

# Explanation: The longest increasing subsequence is [1,2,3,7], which has a length of 4.

# Example 2:

# Input: nums = [0,3,1,3,2,3]

# Output: 4

# Constraints:

# 1 <= nums.length <= 1000
# -1000 <= nums[i] <= 1000



# Topics

# Array Binary Search Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n ^ 2) time and O(n ^ 2) space, where n is the size of the input array.



# Hint 1

# A subsequence is formed by selecting elements while maintaining their order. Using recursion, we can generate all subsequences. The recursive function returns the length of the longest increasing subsequence up to index i, processing from left to right. At each step, we decide whether to include or exclude the current element.



# Hint 2

# Since the sequence must be increasing, we represent choices by adding 1 when including an element and 0 when excluding it. In recursion, how can we ensure the current element is greater than the previous one? Perhaps additional information is needed to process it.



# Hint 3

# We can store the index of the previously chosen element as j, making it easier to process the current element at index i. If and only if j == -1 or nums[i] > nums[j], we include the current element and extend the recursive path. Can you determine the recurrence relation? At most, two recursive calls are made at each recursion step.



# Hint 4

# We stop the recursion when index i goes out of bounds and return 0 since no more elements can be added. The initial recursion call starts with j = -1. At each step, we include the current element if it is greater than the previous one and continue the recursion, or we exclude it and explore the next possibility. We return the maximum value obtained from both paths.



# Hint 5

# The time complexity of this approach is exponential. We can use memoization to store results of recursive calls and avoid recalculations. A hash map or a 2D array can be used to cache these results.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 62.5%


from typing import List
import random
import traceback


class Solution:
    def using_dp(self, nums):
        nl = len(nums)
        memo = {}
        # print(nums)

        def dfs(i, j):
            if i == nl:
                return 0

            if (i, j) in memo:
                return memo[(i, j)]

            take = 0
            if j == -1 or nums[i] > nums[j]:
                take = 1 + dfs(i+1, i)
            skip = dfs(i+1, j)
            memo[(i, j)] = max(take, skip)
            return memo[(i, j)]
        
        return dfs(0, -1)


    def length_of_lis(self, nums: List[int]) -> int:
        return self.using_dp(nums)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.longest_increasing_subsequence
# (nums, expected) - strictly increasing: equal numbers don't count as going up
rng = random.Random(12)
random_1000 = [rng.randint(-1000, 1000) for _ in range(1000)]
random_300 = [rng.randint(0, 20) for _ in range(300)]            # lots of repeats

tests = [
    ([1, 33, 29, 35, 28, 39, 27, 40, 41, 2, 3, 4, 5, 6, 7], 7),                      # example 1: 1, 2, 3, 7
    ([9,1,4,2,3,3,7], 4),                      # example 1: 1, 2, 3, 7
    ([0,3,1,3,2,3], 4),                        # example 2: 0, 1, 2, 3
    ([5], 1),                                  # one number
    ([1,2], 2),
    ([2,1], 1),
    ([7,7,7,7], 1),                            # all equal: equal isn't increasing
    ([1,2,3,4,5], 5),                          # already increasing
    ([5,4,3,2,1], 1),                          # decreasing: any single number
    ([10,9,2,5,3,7,101,18], 4),                # 2, 3, 7, 18 (or 101)
    ([4,10,4,3,8,9], 3),                       # 3, 8, 9 or 4, 8, 9
    ([1,3,6,7,9,4,10,5,6], 6),                 # 1, 3, 6, 7, 9, 10: greedy on the later small ones fails
    ([3,1,2], 2),                              # the best one doesn't start at index 0
    ([2,2,3], 2),
    ([1,5,2,6,3,7], 4),                        # 1, 2, 3, 7: skip the bigger ones in between
    ([-1,-2,0,-3,1], 3),                       # negatives
    ([-1000,1000], 2),                         # value limits
    ([1000,-1000], 1),
    ([0,8,4,12,2,10,6,14,1,9,5,13,3,11,7,15], 6),
    ([3,5,6,2,5,4,19,5,6,7,12], 6),            # 2, 4, 5, 6, 7, 12: restarts low beat the early run
    ([1,1,2,2,3,3], 3),                        # duplicates in a rising list
    (list(range(-500, 500)), 1000),            # max length, all increasing
    (list(range(1000, 0, -1)), 1),             # max length, all decreasing
    ([0] * 1000, 1),                           # max length, all equal
    ([i % 2 for i in range(1000)], 2),         # 0, 1, 0, 1, ...
    ([v for i in range(500) for v in (i, -i)], 500),   # 0, 0, 1, -1, 2, -2, ...
    (list(range(500, 1000)) + list(range(500)), 500),  # two runs, second one is lower
    (random_1000, 59),                         # 1000 random numbers
    (random_300, 18),                          # 300 random numbers from 0 to 20
]

def short(xs):
    return str(xs) if len(xs) <= 12 else f"[{len(xs)} numbers]"

passed = 0
for nums, expected in tests:
    try:
        got = sol.length_of_lis(nums[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(nums)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
