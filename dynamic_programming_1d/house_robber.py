# House Robber
# Medium
# Topics
# Company Tags
# Hints

# You are given an integer array nums where nums[i] represents the amount of money the ith house has. The houses are arranged in a straight line, i.e. the ith house is the neighbor of the (i-1)th and (i+1)th house.

# You are planning to rob money from the houses, but you cannot rob two adjacent houses because the security system will automatically alert the police if two adjacent houses were both broken into.

# Return the maximum amount of money you can rob without alerting the police.




# Example 1:

# Input: nums = [1,1,3,3]

# Output: 4

# Explanation: nums[0] + nums[2] = 1 + 3 = 4.




# Example 2:

# Input: nums = [2,9,8,3,6]

# Output: 16

# Explanation: nums[0] + nums[2] + nums[4] = 2 + 8 + 6 = 16.




# Constraints:

# 1 <= nums.length <= 100
# 0 <= nums[i] <= 100



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n) time and O(n) space, where n is the number of houses.



# Hint 1

# Can you think of this problem in terms of recursion? Consider drawing a decision tree where, at each step, we can choose to rob the house or skip it. If we rob the current house, we cannot rob the next or the previous house. Can you derive a recurrence relation to solve the problem?



# Hint 2

# We can recursively start from the first house and branch paths accordingly. If we rob the current house, we skip the next house; otherwise, we move to the next house. The recurrence relation can be expressed as max(nums[i] + dfs(i + 2), dfs(i + 1)), where i is the current house and dfs is the recursive function. Can you determine the base condition to stop the recursion?



# Hint 3

# The base condition would be to return 0 when i goes out of bounds. This recursion can leads to O(2^n) time solution. Can you think of a better way? Maybe you should try to avoid recalculating the result for a recursive call.



# Hint 4

# We can use Memoization to avoid recalculating the result multiple times for a recursive call. By storing the result of each recursive call in a hash map or an array using i as the parameter, we can immediately return the stored result if the recursion is called with the same i value again. Further optimization can be achieved using advanced techniques like Bottom-Up dynamic programming.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 54.3%


from typing import List
import random
import traceback

def pri(tup):
    return
    print(tup)

class Solution:
    def using_iter(self, nums):
        nl = len(nums)
        res = 0
        max_prev_1 = 0 # max at i-1
        max_prev_2 = 0 # max at i-2
        
        for i in range(nl):
            cur = max_prev_2 + nums[i]
            res = max(cur, max_prev_1)
            max_prev_2 = max_prev_1
            max_prev_1 = res
            
        return res

    # times out
    def using_recur(self, nums):
        def dfs(i):
            if i >= len(nums):
                return 0

            return max(dfs(i+1), nums[i] + dfs(i+2))
        
        return dfs(0)
        

    def rob(self, nums: List[int]) -> int:
        # return self.using_iter(nums)
        return self.using_recur(nums)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.house_robber
# (nums, expected)
rng = random.Random(5)
random_100 = [rng.randint(0, 100) for _ in range(100)]
random_50 = [rng.randint(0, 100) for _ in range(50)]

tests = [
    ([1,1,3,3], 4),                            # example 1
    ([2,9,8,3,6], 16),                         # example 2
    ([5], 5),                                  # one house
    ([0], 0),                                  # one empty house
    ([100], 100),                              # value limit
    ([3,7], 7),                                # two houses: take the bigger one
    ([7,3], 7),
    ([2,1,1,2], 4),                            # rob the first and last: they are 3 apart, not 2
    ([5,1,1,5], 10),                           # same idea, bigger gap pays off
    ([1,2,3,1], 4),
    ([2,7,9,3,1], 12),
    ([1,3,1,3,100], 103),                      # skip two in a row to reach the 100
    ([100,1,1,100,1,1,100], 300),              # the big ones are 3 apart every time
    ([0,0,0], 0),                              # nothing to take
    ([4,1,2,7,5,3,1], 14),
    ([10,1,1,10,1,1,10,1,1,10], 40),           # every 3rd house
    ([1,100,1,1,100,1], 200),
    ([6,6,6,6,6], 18),                         # all equal, odd count: take houses 0, 2, 4
    ([100]*100, 5000),                         # max length, all max
    ([0]*100, 0),                              # max length, all empty
    ([1,0]*50, 50),                            # max length, money on even houses
    ([0,100]*50, 5000),                        # max length, money on odd houses
    (list(range(100)), 2500),                  # 0, 1, 2, ..., 99
    ([1,1,100]*33 + [1], 3301),                # max length, the 100s are 3 apart
    (random_100, 2758),                        # 100 random houses
    (random_50, 1569),                         # 50 random houses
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
