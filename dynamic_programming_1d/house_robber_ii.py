# House Robber II
# Medium
# Topics
# Company Tags
# Hints

# You are given an integer array nums where nums[i] represents the amount of money the ith house has. The houses are arranged in a circle, i.e. the first house and the last house are neighbors.

# You are planning to rob money from the houses, but you cannot rob two adjacent houses because the security system will automatically alert the police if two adjacent houses were both broken into.

# Return the maximum amount of money you can rob without alerting the police.

# Example 1:

# Input: nums = [3,4,3]

# Output: 4

# Explanation: You cannot rob nums[0] + nums[2] = 6 because nums[0] and nums[2] are adjacent houses. The maximum you can rob is nums[1] = 4.

# Example 2:

# Input: nums = [2,9,8,3,6]

# Output: 15

# Explanation: You cannot rob nums[0] + nums[2] + nums[4] = 16 because nums[0] and nums[4] are adjacent houses. The maximum you can rob is nums[1] + nums[4] = 15.

# Constraints:

# 1 <= nums.length <= 100
# 0 <= nums[i] <= 200



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n) time and O(n) space, where n is the number of houses.



# Hint 1

# First, consider solving the problem to get the maximum money after robbing without the condition that 'the first and last houses are adjacent'. Can you express this using a recurrence relation? Perhaps you could draw a decision tree, as at each step, you can either rob the current house and skip the next one or skip the current house and move to the next.



# Hint 2

# The recurrence relation can be expressed as max(nums[i] + dfs(i + 2), dfs(i + 1)), where i is the current house and dfs is the recursive function. The base condition for this recursion would be to return 0 when i goes out of bounds. This solution results in O(2^n) time complexity because, at each recursive step, we branch into two paths. Can you think of a way to avoid recalculating the result for the same recursive call multiple times?



# Hint 3

# We can use memoization to store the result of a recursive function in a hash map or an array and immediately return this value when the function is called again with the same parameter values. How would you implement this? How would you solve the problem if the first and last houses are adjacent to each other? Perhaps you should consider skipping any one house between the two.



# Hint 4

# We can create two arrays from the given array. The first will include houses from the first house to the second-to-last house, and the second will include houses from the second house to the last house. We can run the recursive function on both arrays independently and return the maximum result between the two. Advanced techniques such as bottom-up dynamic programming can further optimize the solution.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 48.5%


from typing import List
import random
import traceback


class Solution:
    def using_iter(self, nums):
        nl = len(nums)
        
        def loot(a, b):
            prev_one_sum = 0
            prev_two_sum = 0
        
            for i in range(a, b):
                if prev_one_sum < (prev_two_sum + nums[i]):
                    res = prev_two_sum + nums[i]
                else:
                    res = prev_one_sum
                
                prev_two_sum = prev_one_sum
                prev_one_sum = res
            
            return prev_one_sum
        
        res = max(loot(0, nl-1 if nl > 1 else 1), loot(1, nl))

        return res

    def rob(self, nums: List[int]) -> int:
        return self.using_iter(nums)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.house_robber_ii
# (nums, expected) - the houses are in a circle: the first and last are neighbours
rng = random.Random(9)
random_100 = [rng.randint(0, 200) for _ in range(100)]
random_51 = [rng.randint(0, 200) for _ in range(51)]

tests = [
    ([3,4,3], 4),                              # example 1: first and last can't both be robbed
    ([2,9,8,3,6], 15),                         # example 2
    ([5], 5),                                  # one house: it has no neighbour, rob it
    ([0], 0),
    ([200], 200),                              # value limit
    ([3,7], 7),                                # two houses are neighbours both ways
    ([7,3], 7),
    ([1,2,3], 3),                              # three houses: all touch, take one
    ([2,3,2], 3),
    ([1,2,3,1], 4),
    ([1,2,1,1], 3),
    ([5,1,1,5], 6),                            # 5 + 5 would be 10 in a line, but they touch here
    ([200,1,1,1], 201),                        # take the first, so the last is off-limits
    ([1,1,1,200], 201),                        # take the last, so the first is off-limits
    ([200,0,0,200], 200),                      # two big houses that touch: only one
    ([4,1,2,7,5,3,1], 14),
    ([6,6,6,6,6], 12),                         # odd count, all equal: 3 in a line, only 2 in a circle
    ([6,6,6,6], 12),                           # even count, all equal: every other one still works
    ([0,0,0], 0),
    ([10,1,1,10,1,1,10], 21),                  # first and last 10 touch
    ([1,3,1,3,100], 103),
    ([200]*100, 10000),                        # max length, even count
    ([200]*99, 9800),                          # odd count: lose one house to the circle
    ([0]*100, 0),
    ([1,0]*50, 50),
    ([200] + [0]*98 + [200], 200),             # max length, only the two touching ends have money
    (list(range(100)), 2500),                  # 0, 1, 2, ..., 99
    (random_100, 5589),                        # 100 random houses
    (random_51, 3051),                         # 51 random houses
]

def short(xs):
    return str(xs) if len(xs) <= 10 else f"[{len(xs)} houses]"

passed = 0
for nums, expected in tests:
    try:
        got = sol.rob(nums[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(nums)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
