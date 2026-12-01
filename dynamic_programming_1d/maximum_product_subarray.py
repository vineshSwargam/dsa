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


class Solution:
    def max_product(self, nums: List[int]) -> int:


sol = Solution()
nums = [2,4,-3,5] # Output 8
# nums = [-3,0,-2] # Output 0



print(sol.max_product(nums))
