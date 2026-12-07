# Climbing Stairs
# Easy
# Topics
# Company Tags
# Hints

# You are given an integer n representing the number of steps to reach the top of a staircase. You can climb with either 1 or 2 steps at a time.

# Return the number of distinct ways to climb to the top of the staircase.

# Example 0:
# Input: n = 1
# Output: 1
# Explanation:
# 1 = 1

# Example 1:
# Input: n = 2
# Output: 2
# Explanation:
# 1 + 1 = 2
# 2 = 2

# Example 2:
# Input: n = 3
# Output: 3
# Explanation:
# 1 + 1 + 1 = 3
# 1 + 2 = 3
# 2 + 1 = 3

# Example 3:
# Input: n = 4
# Output: 5
# Explanation:
# 1 + 1 + 1 + 1 = 4
# 1 + 1 + 2     = 4
# 1 + 2 + 1     = 4
# 2 + 1 + 1     = 4
# 2 + 2         = 4

# Example 4:
# Input: n = 5
# Output: 7
# Explanation:
# 1 + 1 + 1 + 1 = 4
# 1 + 1 + 2     = 4
# 1 + 2 + 1     = 4
# 2 + 1 + 1     = 4
# 2 + 2         = 4

# Constraints:

# 1 <= n <= 45


# Topics

# Math Dynamic Programming Memoization


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n) time and O(n) space, where n is the number of steps.



# Hint 1

# At each step, we have two choices: climb one step or climb two steps. We can solve this by considering both options and picking the minimum using recursion. However, this results in O(2^n) time complexity. Can you think of a better approach? Perhaps, try to avoid the repeated work of calling recursion more than once with same parameters.



# Hint 2

# This is a Dynamic Programming problem. We can use Memoization to avoid repeated work. Create an n-sized array cache to store the results of recursive calls. When the recursion is called with specific parameters, return the stored value if it has already been computed. How would you implement this?



# Hint 3

# We start the initial recursion with i = 0, indicating that we are at position i. We first check if the current recursion with the given i is already cached. If it is, we immediately return the stored value. Otherwise, we perform the recursion, store the result in the cache, and then return it. Can you think of the base condition to stop the recursion?



# Hint 4

# At each recursion, we perform two recursive calls: one for climbing one step and another for climbing two steps. The minimum return value between the two is the result for the current recursion. The base condition is to return 0 if i == n. This is a one-dimensional dynamic programming problem, which can be further optimized using more advanced techniques.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 65.4%


import traceback


class Solution:
    def using_iter_dp(self, n: int) -> int:
        # return the number of distinct ways to reach the top of the stairs.
        n_min_2, n_min_1 = 1, 1 # n-2, n-1. Starting with n = 0, 1
        for i in range(2, n+1):
            res = n_min_2 + n_min_1
            n_min_2 = n_min_1
            n_min_1 = res

        return n_min_1

    # this solution times out, we need dp to solve it.
    def using_recur(self, n):
        res = 0

        def dfs(count):
            nonlocal res

            if count > n:
                return
            if count == n:
                res += 1

            dfs(count+1)
            dfs(count+2)
        
        dfs(0)
        return res


    def climb_stairs(self, n: int) -> int:
        # return self.using_recur(n)
        return self.using_iter_dp(n)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.climbing_stairs
# (n, expected)
tests = [
    (2, 2),                    # example 1: 1+1, 2
    (3, 3),                    # example 2: 1+1+1, 1+2, 2+1
    (1, 1),                    # smallest: only 1
    (4, 5),                    # 1111, 112, 121, 211, 22
    (5, 8),
    (6, 13),
    (7, 21),
    (10, 89),
    (15, 987),
    (20, 10946),
    (25, 121393),
    (30, 1346269),             # plain recursion (no memo) starts getting slow around here
    (35, 14930352),
    (38, 63245986),
    (40, 165580141),
    (44, 1134903170),
    (45, 1836311903),          # max n
]

passed = 0
for n, expected in tests:
    try:
        got = sol.climb_stairs(n)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  n={n} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
