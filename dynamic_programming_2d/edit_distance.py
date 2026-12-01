# Edit Distance
# Medium
# Topics
# Company Tags
# Hints

# You are given two strings word1 and word2, each consisting of lowercase English letters.

# You are allowed to perform three operations on word1 an unlimited number of times:

# Insert a character at any position
# Delete a character at any position
# Replace a character at any position

# Return the minimum number of operations to make word1 equal word2.

# Example 1:

# Input: word1 = "monkeys", word2 = "money"

# Output: 2

# Explanation:
# monkeys -> monkey (remove s)
# monkey -> money (remove k)

# Example 2:

# Input: word1 = "neatcdee", word2 = "neetcode"

# Output: 3

# Explanation:
# neatcdee -> neetcdee (replace a with e)
# neetcdee -> neetcde (remove last e)
# neetcde -> neetcode (insert o)

# Constraints:

# 0 <= word1.length, word2.length <= 100
# word1 and word2 consist of lowercase English letters.



# Topics

# String Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(m * n) time and O(m * n) space, where m and n are the lengths of the strings word1 and word2, respectively.



# Hint 1

# Try to think in terms of recursion and visualize it as a decision tree, as we have choices at each recursion step. Can you determine the recurrence relation and base cases?



# Hint 2

# We recursively iterate through the strings using indices i and j for word1 and word2, respectively. If the characters at the current indices match, we increment both indices without counting an operation. Otherwise, we have three choices: insert the character at the current index of word1 (increment j), delete the current character of word1 (increment i), or replace the character at index i in word1 (increment both i and j).



# Hint 3

# If index i goes out of bounds, we return the number of remaining characters in word2 (using insert operations). If index j goes out of bounds, we return the number of remaining characters in word1 (using delete operations). At each step, we return the minimum operation path. This approach is exponential. Can you think of a way to optimize it?



# Hint 4

# We can use memoization to cache the results and avoid redundant calculations. A hash map or a 2D array can be used to store these results.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 66.4%


class Solution:
    def min_distance(self, word1: str, word2: str) -> int:


sol = Solution()
word1, word2 = "monkeys", "money" # Output 2
# word1, word2 = "neatcdee", "neetcode" # Output 3



print(sol.min_distance(word1, word2))
