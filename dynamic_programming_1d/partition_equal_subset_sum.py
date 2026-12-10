# Partition Equal Subset Sum
# Medium
# Topics
# Company Tags
# Hints

# You are given an array of positive integers nums.

# Return true if you can partition the array into two subsets, subset1 and subset2 where sum(subset1) == sum(subset2). Otherwise, return false.

# Example 1:

# Input: nums = [1,2,3,4]

# Output: true

# Explanation: The array can be partitioned as [1, 4] and [2, 3].

# Example 2:

# Input: nums = [1,2,3,4,5]

# Output: false

# Constraints:

# 1 <= nums.length <= 100
# 1 <= nums[i] <= 50



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n * t) time and O(n * t) space, where n is the size of the input array and t is half the sum of the array elements.



# Hint 1

# If the sum of the array elements is not even, we can immediately return false. Think in terms of recursion, where we try to build a subset with a sum equal to half of the total sum. If we find such a subset, the remaining elements will automatically form another subset with the same sum. The entire array can also be considered as one subset, with the other being empty. Can you visualize this as a decision tree to process the array recursively?



# Hint 2

# We recursively iterate through the array with index i. At each step, we decide whether to include the current element in the subset or not. Instead of forming the subset explicitly, can you think of a better approach? Maybe you only need to track the subset sum rather than generating the subset itself.



# Hint 3

# We can track the subset sum using a variable curSum. At each step, we make two recursive calls. If adding the current element does not exceed the target, we include it. If either path leads to a solution, we immediately return true. Can you determine the base case for this recursion? All elements in the array are positive.



# Hint 4

# If curSum equals half the sum of the array elements, we return true. If index i goes out of bounds, we return false. This solution is exponential, but we can use memoization to cache recursive call results and avoid redundant computations. We can use a hash map or a 2D array with dimensions n * t, where n is the size of the input array and t is half the sum of the input array elements.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 64.2%


import random
import traceback
from typing import List


class Solution:
    def using_dp(self, nums: List[int]) -> bool:
        nl = len(nums)
        # sort for break early when sum exceeds target and to avoid duplicates
        nums.sort()
        memo = set()
        tot = 0

        for n in nums:
            tot += n
        
        if tot % 2 != 0:
            return False
        
        def bt(i, sub_sum):
            if sub_sum == tot/2:
                return True
        
            if (i, sub_sum) in memo:
                return False

            for j in range(i, nl):
                if j>i and nums[j-1] == nums[j]:
                    continue
                new_sum = sub_sum + nums[j]

                if new_sum > tot/2:
                    memo.add((j, sub_sum))
                    break # because all subs from hereon will be greater since nums is sorted

                elif bt(j+1, new_sum):
                    return True
            
            return False
            
        
        return bt(0, 0)

    def can_partition(self, nums: List[int]) -> bool:
        return self.using_dp(nums)


sol = Solution()

rng = random.Random(1)
r1 = [rng.randint(1, 50) for _ in range(100)]
r2 = [rng.randint(1, 50) for _ in range(31)]

# (nums, expected)
tests = [
    ([1,2,3,4], True),                         # example 1: [1,4] and [2,3]
    ([1,2,3,4,5], False),                      # example 2: sum 15 is odd
    ([1], False),                              # one number can't be split
    ([50], False),
    ([1,1], True),                             # two equal numbers
    ([1,2], False),                            # even count, still unequal
    ([2,2,2,2], True),
    ([1,5,11,5], True),                        # [11] and [1,5,5]
    ([1,2,3,5], False),                        # sum 11 is odd
    ([1,2,5], False),                          # sum 8 is even, but no subset makes 4
    ([3,3,3,4,5], True),                       # [3,3,3] and [4,5]
    ([2,2,3,5], False),                        # sum 12 is even, but no subset makes 6
    ([1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,100], False),  # 29 ones + 100: odd sum
    ([7,1,1,1,1,1,1,1], True),                 # one big number vs all the small ones
    ([8,1,1,1,1,1,1,1], False),                # sum 15 is odd
    ([10,1,1,1,1,1,1,1,1], False),             # big one is 10, the rest only add up to 8
    ([3,1,1,2,2,1], True),                     # [3,2] and [1,1,2,1]
    ([1,2,3,6], True),                         # [6] and [1,2,3]
    ([4,4,4,4,4,4,4,4,4,6], False),            # all even numbers, but half the sum (21) is odd
    ([23,13,11,7,6,5,5], True),                # sum 70: [23,7,5] and [13,11,6,5]
    ([14,9,8,4,3,2], True),                    # sum 40: [14,4,2] and [9,8,3]
    ([1,3,4,4], False),                        # sum 12 is even, but no subset makes 6
    ([1,50,50,1], True),
    ([50]*100, True),                          # max length, max values
    ([1]*99 + [3], True),                      # sum 102: [3] + 48 ones makes 51
    ([1]*100, True),                           # max length, smallest values
    ([50]*99 + [1], False),                    # odd sum
    ([49]*50 + [50]*50, True),                 # sum 4950, need 2475: 25 of each
    ([2]*99 + [1, 1], True),                   # many duplicates
    (r1, True),                                # 100 random numbers from 1 to 50
    (r2, False),                               # 31 random numbers, odd sum
]

def short(xs):
    return str(xs) if len(xs) <= 12 else f"[{len(xs)} numbers]"

passed = 0
for nums, expected in tests:
    try:
        got = sol.can_partition(nums[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(nums)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
