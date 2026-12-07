# Maximum Product Subarray
# Medium
# Topics
# Company Tags
# Hints

# Given an integer array nums, find a subarray that has the largest product, and return the product.

# A subarray is a contiguous non-empty sequence of elements within an array.

# You can assume the output will fit into a 32-bit integer.

# Note that the product of an array with a single element is the value of that element.

# Example 1:

# Input: nums = [2,4,-3,5]

# Output: 8

# Explanation: [2,4] has the largest product 8.




# Example 2:

# Input: nums = [-3,0,-2]

# Output: 0

# Explanation: The result cannot be 6, because [-3,-2] is not a subarray.




# Constraints:

# 1 <= nums.length <= 20,000
# -10 <= nums[i] <= 10
# The product of any subarray of nums is guaranteed to fit in a 32-bit integer.



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution with O(n) time and O(1) space, where n is the size of the input array.



# Hint 1

# A brute force solution would be to find the product for every subarray and then return the maximum among all the products. This would be an O(n ^ 2) approach. Can you think of a better way? Maybe you should think of a dynamic programming approach.



# Hint 2

# Try to identify a pattern by finding the maximum product for an array with two elements and determining what values are needed when increasing the array size to three. Perhaps you only need two values when introducing a new element.



# Hint 3

# We maintain both the minimum and maximum product values and update them when introducing a new element by considering three cases: starting a new subarray, multiplying with the previous max product, or multiplying with the previous min product. The max product is updated to the maximum of these three, while the min product is updated to the minimum. We also track a global max product for the result. This approach is known as Kadane's algorithm.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 44.2%


import traceback
from typing import List

class Solution:
    def using_dp(self, nums):
        res = float('-inf')
        nl = len(nums)
        prod = 1
        rev_prod = 1

        for i in range(nl):
            j = nl-1-i
            prod = (prod * nums[i]) if i > 0 and nums[i-1] != 0 else nums[i]
            res = max(prod, res)

            rev_prod = (rev_prod * nums[j]) if j+1 < nl and nums[j+1] != 0 else nums[j]
            res = max(rev_prod, res) 

        return res

    def using_kadane(self, nums):
        res = float('-inf')
        cur_max = 1
        cur_min = 1

        for n in nums:
            prod = cur_max * n
            cur_max = max(n, cur_max*n, cur_min*n)
            cur_min = min(n, prod, cur_min*n)
            res = max(cur_max, res)
        
        return res

            
    def max_product(self, nums: List[int]) -> int:
        # return self.using_dp(nums)
        return self.using_kadane(nums)


sol = Solution()

# (nums, expected)
tests = [
    ([2,4,-3,5], 8),                       # example 1: [2,4]
    ([-3,0,-2], 0),                        # example 2: [-3,-2] isn't contiguous
    ([5], 5),                              # single element
    ([-5], -5),                            # single negative: must return it, not 0
    ([0], 0),
    ([-1], -1),
    ([-2,-3], 6),                          # two negatives cancel
    ([-2,3], 3),
    ([-1,-1], 1),
    ([-10,-10], 100),
    ([2,3,-2,4], 6),                       # classic: [2,3]
    ([-2,3,-4], 24),                       # whole array, min flips to max at the end
    ([3,-1,4], 4),                         # one negative splits it
    ([2,-1,1,1], 2),
    ([-2,-3,-4], 12),                      # odd negatives: drop one end
    ([-4,-3,-2], 12),
    ([-1,-2,-9,-6], 108),                  # even negatives: whole array
    ([2,-5,-2,-4,3], 24),                  # [-2,-4,3]
    ([0,2], 2),
    ([-2,0,-1], 0),                        # zero beats both negatives
    ([-1,0,-1], 0),
    ([0,-2,0], 0),
    ([0,0,0], 0),
    ([1,1,1], 1),
    ([-1,-2,-3,0], 6),                     # best part ends right before a zero
    ([2,0,3,0,4], 4),                      # zeros split into separate pieces
    ([-2,0,-3,0,-4], 0),
    ([6,-3,-10,0,2], 180),                 # [6,-3,-10]
    ([1,0,-1,2,3,-5,-2], 60),              # [2,3,-5,-2]
    ([10,10,10], 1000),
    ([10]*9, 1000000000),                  # near the 32-bit limit
    ([1]*20000, 1),                        # max length
    ([0]*19999 + [-3], 0),
    ([-1]*20000, 1),                       # even count of -1s: whole array
    ([-1]*19999, 1),                       # odd count: drop one end
]

passed = 0
for nums, expected in tests:
    try:
        got = sol.max_product(nums)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    label = nums if len(nums) <= 12 else f'[{len(nums)} items]'
    print(f"{'PASS' if ok else 'FAIL'}  nums={label} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
