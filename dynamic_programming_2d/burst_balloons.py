# Burst Balloons
# Hard
# Topics
# Company Tags
# Hints

# You are given an array of integers nums of size n. The ith element represents a balloon with an integer value of nums[i]. You must burst all of the balloons.

# If you burst the ith balloon, you will receive nums[i - 1] * nums[i] * nums[i + 1] coins. If i - 1 or i + 1 goes out of bounds of the array, then assume the out of bounds value is 1.

# Return the maximum number of coins you can receive by bursting all of the balloons.

# Example 1:

# Input: nums = [4,2,3,7]

# Output: 143

# Explanation:
# nums = [4,2,3,7] --> [4,3,7] --> [4,7] --> [7] --> []
# coins =  4*2*3    +   4*3*7   +  1*4*7  + 1*7*1 = 143

# Constraints:

# n == nums.length
# 1 <= n <= 300
# 0 <= nums[i] <= 100



# Topics

# Array Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution with O(n ^ 3) time and O(n ^ 2) space, where n is the size of the input array.



# Hint 1

# Try to simulate the process recursively by passing the array to the recursive function. At each step, iterate through the array, pop an element, and recursively apply the same process to the two subarrays on both sides of the popped element, returning the maximum result from all recursive paths. This approach is exponential. Can you think of a way to optimize it? Maybe you should consider observing the subproblems instead of modifying the array.



# Hint 2

# Instead of passing the array, we can pass the range of indices l and r that need to be processed. We pad the input array with 1s on both sides for easier computation, but l and r represent the first and last indices of the original input array. Can you think of a reverse engineering approach for popping elements?



# Hint 3

# We determine the result by considering each element as the last one to be popped in the current range. For each element, we calculate its value by multiplying it with the elements at l - 1 and r + 1, then recursively solve the subproblems for the ranges (l, i - 1) and (i + 1, r), where i is the current element in the given range. Can you think of a way to optimize and avoid redundant calculations?



# Hint 4

# We can use memoization to cache the results of recursive calls and avoid redundant calculations. A hash map or a 2D array can be used to store results since the recursive function parameters l and r are within the range of the input array size.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 66.9%


class Solution:
    def max_coins(self, nums: List[int]) -> int:


sol = Solution()
nums = [4,2,3,7] # Output 143



print(sol.max_coins(nums))
