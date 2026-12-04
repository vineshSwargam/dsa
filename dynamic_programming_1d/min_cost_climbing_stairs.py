# Min Cost Climbing Stairs
# Easy
# Topics
# Company Tags
# Hints

# You are given an array of integers cost where cost[i] is the cost of taking a step from the ith floor of a staircase. After paying the cost, you can step to either the (i + 1)th floor or the (i + 2)th floor.

# You may choose to start at the index 0 or the index 1 floor.

# Return the minimum cost to reach the top of the staircase, i.e. just past the last index in cost.

# Example 1:

# Input: cost = [1,2,3]

# Output: 2

# Explanation: We can start at index = 1 and pay the cost of cost[1] = 2 and take two steps to reach the top. The total cost is 2.

# Example 2:

# Input: cost = [1,2,1,2,1,1,1]

# Output: 4

# Explanation: Start at index = 0.

# Pay the cost of cost[0] = 1 and take two steps to reach index = 2.
# Pay the cost of cost[2] = 1 and take two steps to reach index = 4.
# Pay the cost of cost[4] = 1 and take two steps to reach index = 6.
# Pay the cost of cost[6] = 1 and take one step to reach the top.
# The total cost is 4.

# Constraints:

# 2 <= cost.length <= 100
# 0 <= cost[i] <= 100



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n) time and O(n) space, where n is the number of steps on the staircase.



# Hint 1

# Can you find the recurrence relation to solve the problem, given that at each step we have two options: going one step or two steps? Consider drawing a decision tree where we branch into two paths at each step. By exploring every path, we can get the minimum cost. However, this results in an O(2^n) time solution. Can you think of a better approach? Is there any repeated work in the decision tree that we can optimize?



# Hint 2

# The recurrence relation can be expressed as cost[i] + min(dfs(i + 1), dfs(i + 2)), where i is the current position and dfs is the recursive function. To avoid recalculating the result of a recursive call multiple times, we can use Memoization. Initialize a cache array of size n, where n is the number of steps on the staircase. How would you implement this?



# Hint 3

# We start the recursion from positions 0 and 1. At each recursive step, before computing the result, we check if the result for the current position has already been calculated. If it has, we return the stored value. Otherwise, we calculate the result for the current position, store it in the cache, and then return the result. What can be the base condition for this recursion to stop?



# Hint 4

# The base condition would be to return 0 if we are at the top of the staircase i >= n. This is a one-dimensional dynamic programming problem. We can further optimize the memoization solution by using advanced techniques such as Bottom-Up dynamic programming based on the recurrance relation.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 75.9%


from typing import List
import random
import traceback


class Solution:
    def using_iter(self, cost):
        n = len(cost)
        res = 0
        min_leave_cost_of_n_min_1 = 0
        min_leave_cost_of_n_min_2 = 0

        for i in range(n+1):
            res = min(min_leave_cost_of_n_min_1, min_leave_cost_of_n_min_2)
            res += cost[i] if i < n else 0
            min_leave_cost_of_n_min_1 = min_leave_cost_of_n_min_2
            min_leave_cost_of_n_min_2 = res

        return res


    # not optimal, times out.
    def using_recur(self, cost):
        n = len(cost)
        res = float('inf')

        def dfs(step, c):
            nonlocal res

            if step > n:
                return
            if step == n:
                res = min(c, res)
                return

            new_c = c + cost[step] if step >= 0 else c
            dfs(step+1, new_c) # current cost c + cost of leaving the current step
            dfs(step+2, new_c)
        
        dfs(-1, 0)
        return res

    def min_cost_climbing_stairs(self, cost: List[int]) -> int:
        # return self.using_recur(cost)
        return self.using_iter(cost)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.min_cost_climbing_stairs
# (cost, expected)
rng = random.Random(11)
random_100 = [rng.randint(0, 100) for _ in range(100)]
random_60 = [rng.randint(0, 100) for _ in range(60)]

tests = [
    ([1,2,3], 2),                          # example 1: start at 1, pay 2, jump to the top
    ([1,2,1,2,1,1,1], 4),                  # example 2
    ([5,10], 5),                           # shortest: start at 0, pay 5, jump 2
    ([10,5], 5),                           # shortest: start at 1, pay 5, step 1
    ([0,0], 0),                            # free steps
    ([100,100], 100),                      # value limits
    ([10,15,20], 15),                      # start at 1 and jump over the 20
    ([1,100,1,1,1,100,1,1,100,1], 6),      # dodge every 100
    ([0,1,2,3], 2),                        # rising
    ([3,2,1,0], 2),                        # falling
    ([1,1,1], 1),                          # start at 1, jump to the top
    ([5,0,0,5], 0),                        # start at 1, land on 2, jump out: both free
    ([0,5,5,0], 5),                        # can't skip both middle 5s
    ([100,0,100,0,100], 0),                # start at 1, only land on the zeros
    ([0,100,0,100,0,100], 0),              # start at 0, only land on the zeros
    ([2,1,1,2,1,1,2], 4),
    ([50]*100, 2500),                      # max length, all the same: jump 2 every time
    ([0]*100, 0),                          # max length, all free
    ([100]*100, 5000),                     # max length, all max
    ([100,0]*50, 0),                       # max length, zeros on odd floors
    ([0,100]*50, 0),                       # max length, zeros on even floors
    (list(range(100)), 2450),              # 0, 1, 2, ..., 99
    (list(range(100, 0, -1)), 2500),       # 100, 99, ..., 1
    (random_100, 1859),                    # 100 random costs
    (random_60, 1149),                     # 60 random costs
]

def short(xs):
    return str(xs) if len(xs) <= 10 else f"[{len(xs)} costs]"

passed = 0
for cost, expected in tests:
    try:
        got = sol.min_cost_climbing_stairs(cost[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(cost)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
