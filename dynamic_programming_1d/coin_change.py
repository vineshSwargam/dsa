# Coin Change
# Medium
# Topics
# Company Tags
# Hints

# You are given an integer array coins representing coins of different denominations (e.g. 1 dollar, 5 dollars, etc) and an integer amount representing a target amount of money.

# Return the fewest number of coins that you need to make up the exact target amount. If it is impossible to make up the amount, return -1.

# You may assume that you have an unlimited number of each coin.

# Example 1:

# Input: coins = [1,5,10], amount = 12

# Output: 3

# Explanation: 12 = 10 + 1 + 1. Note that we do not have to use every kind coin available.

# Example 2:

# Input: coins = [2], amount = 3

# Output: -1

# Explanation: The amount of 3 cannot be made up with coins of 2.

# Example 3:

# Input: coins = [1], amount = 0

# Output: 0

# Explanation: Choosing 0 coins is a valid way to make up 0.

# Constraints:

# 1 <= coins.length <= 10
# 1 <= coins[i] <= 2^31 - 1
# 0 <= amount <= 10000



# Topics

# Array Dynamic Programming Breadth-First Search


# Recommended Time & Space Complexity

# You should aim for a solution with O(n * t) time and O(t) space, where n is the number of coins and t is the given amount.



# Hint 1

# Think of this problem in terms of recursion and try to visualize the decision tree, as there are multiple choices at each step. We start with the given amount. At each step of recursion, we have n coins and branch into paths using coins that are less than or equal to the current amount. Can you express this in terms of a recurrence relation? Also, try to determine the base condition to stop the recursion.



# Hint 2

# If the amount is 0, we return 0 coins. The recurrence relation can be expressed as min(1 + dfs(amount - coins[i])), where we return the minimum coins among all paths. This results in an O(n ^ t) solution, where n is the number of coins and t is the total amount. Can you think of a better approach? Perhaps consider the repeated work and find a way to avoid it.



# Hint 3


# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 56.1%


import traceback
from typing import List


class Solution:
    def using_dp(self, coins, tar):
        reg = sorted(coins) # register
        best = { 0: 0 }

        for num in range(1, tar+1):
            # 9 - [ 1, 3, 4, 5 ]
            best[num] = float('inf')
            for c in reg:
                # print('==== COIN ===')
                if c > num: # all next values will also be greater
                    break
                count = num // c # gives most coins we can take from c to make num
                left = num % c # gives best way to make what is left
                best[num] = min(best[num-c]+1, best[num])
                # print('Count -', count, 'Remaining -', left, 'best way to get rem -', best[left])
                # print('curr best -', best[num], 'best -', count + best[left])

            # print('===== END OF NUM COMPUTE ==')


        if best[tar] == float('inf'):
            return -1
        
        return best[tar]

    def coin_change(self, coins: List[int], amount: int) -> int:
        return self.using_dp(coins, amount)


sol = Solution()

# (coins, amount, expected)
tests = [
    ([1,5,10], 12, 3),                     # example 1: 10 + 1 + 1
    ([2], 3, -1),                          # example 2: odd amount, only 2s
    ([1], 0, 0),                           # example 3: 0 coins make 0
    ([2], 0, 0),                           # amount 0 even when 1 isn't a coin
    ([1], 1, 1),
    ([5], 5, 1),                           # one coin is exactly the amount
    ([2], 4, 2),
    ([3], 7, -1),
    ([1,2,5], 11, 3),                      # 5 + 5 + 1
    ([2,5], 3, -1),
    ([5,10], 3, -1),                       # every coin bigger than the amount
    ([7,11], 1, -1),
    ([3,7], 11, -1),                       # 11 can't be made from 3s and 7s
    ([2,3], 7, 3),                         # 2 + 2 + 3
    # # greedy (take the biggest coin first) gets these wrong
    ([1,3,4], 6, 2),                       # 3 + 3, greedy does 4 + 1 + 1
    ([1,5,6,9], 11, 2),                    # 5 + 6, greedy does 9 + 1 + 1
    ([1,7,10], 14, 2),                     # 7 + 7, greedy does 10 + 1 + 1 + 1 + 1
    ([186,419,83,408], 6249, 20),          # classic tricky one
    # huge coin values
    ([2147483647], 2, -1),                 # coin far bigger than the amount
    ([1,2147483647], 2, 2),
    # max amount
    ([1], 10000, 10000),                   # deepest possible answer
    ([10000], 10000, 1),
    ([9999], 10000, -1),
    ([7], 10000, -1),
    ([4,6], 10000, 1667),                  # 1666 sixes + 1 four
    ([3,5], 10000, 2000),
    ([10000,1], 9999, 9999),               # the big coin is useless
    ([2,4,6,8,10,12,14,16,18,20], 9999, -1),  # all even coins, odd amount
    ([1,2,5,10,20,50,100,200,500,1000], 9999, 18),  # real-world denominations
]

passed = 0
for coins, amount, expected in tests:
    try:
        got = sol.coin_change(coins, amount)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  coins={coins} amount={amount} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
