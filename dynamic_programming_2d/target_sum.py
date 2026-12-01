# Target Sum
# Medium
# Topics
# Company Tags
# Hints

# You are given an array of integers nums and an integer target.

# For each number in the array, you can choose to either add or subtract it to a total sum.

# For example, if nums = [1, 2], one possible sum would be "+1-2=-1".

# If nums=[1,1], there are two different ways to sum the input numbers to get a sum of 0: "+1-1" and "-1+1".

# Return the number of different ways that you can build the expression such that the total sum equals target.

# Example 1:

# Input: nums = [2,2,2], target = 2

# Output: 3

# Explanation: There are 3 different ways to sum the input numbers to get a sum of 2.
# +2 +2 -2 = 2
# +2 -2 +2 = 2
# -2 +2 +2 = 2

# Constraints:

# 1 <= nums.length <= 20
# 0 <= nums[i] <= 1000
# -1000 <= target <= 1000



# Topics

# Array Dynamic Programming Backtracking


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n * m) time and O(n * m) space, where n is the size of the input array and m is the sum of all the elements in the array.



# Hint 1

# Try to think in terms of recursion and visualize it as a decision tree, where we have two choices at each recursion step: assigning a positive or negative sign.



# Hint 2

# We recursively iterate through the array using index i, tracking the current sum along the recursive path. Each step branches into two paths, and we sum the number of ways to reach the target. If the index i goes out of bounds, we return 1 if the current sum equals the target; otherwise, we return 0.



# Hint 3

# This approach is exponential. We can use memoization to cache recursive call results and avoid redundant calculations. A hash map or a 2D array with modifications can be used for caching. If using a 2D array, the dimensions can be (n * (2m + 1)), where n is the array size and m represents the sum of the array elements.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 54.8%


class Solution:
    def find_target_sum_ways(self, nums: List[int], target: int) -> int:


sol = Solution()
nums, target = [2,2,2], 2 # Output 3



print(sol.find_target_sum_ways(nums, target))
