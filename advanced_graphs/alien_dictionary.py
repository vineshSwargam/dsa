# Alien Dictionary
# Hard
# Topics
# Company Tags
# Hints

# There is a new alien language that uses the English alphabet, but the order of the letters is unknown.

# You are given a list of strings words from the alien language's dictionary. It is claimed that the strings in words are sorted lexicographically by the rules of this new language.

# If this claim is incorrect, and the given arrangement of strings in words cannot correspond to any order of letters, return "".

# Otherwise, return a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules. If there are multiple solutions, return any of them.

# A string a is lexicographically smaller than a string b if either of the following is true:

# The first letter where they differ is smaller in a than in b.
# a is a prefix of b and a.length < b.length.



# Example 1:

# Input: words = ["z","o"]

# Output: "zo"

# Explanation:
# From "z" and "o", we know 'z' < 'o', so return "zo".




# Example 2:

# Input: words = ["hrn","hrf","er","enn","rfnn"]

# Output: "hernf"

# Explanation:

# from "hrn" and "hrf", we know 'n' < 'f'
# from "hrf" and "er", we know 'h' < 'e'
# from "er" and "enn", we know 'r' < 'n'
# from "enn" and "rfnn" we know 'e' < 'r'
# so one possible solution is "hernf"



# Example 3:

# Input: words = ["abc","ab"]

# Output: ""

# Explanation:
# The second word is a prefix of the first word, but the first word appears before the second. This is impossible in a valid lexicographical ordering, so return "".




# Constraints:

# 1 <= words.length <= 100
# 1 <= words[i].length <= 100
# words[i] consists of only lowercase English letters.



# Topics

# Array String Depth-First Search Breadth-First Search Graph Theory Topological Sort


# Recommended Time & Space Complexity

# You should aim for a solution with O(N + V + E) time and O(V + E) space, where N is the sum of the lengths of all the strings, V is the number of unique characters (vertices), and E is the number of edges.



# Hint 1

# Can you think of this as a graph problem? Characters from a through z are nodes. What could the edges represent here? How can you create edges from the given words? Perhaps you should try comparing two adjacent words.



# Hint 2

# The relative ordering of the characters can be treated as edges. For example, consider the words ordered as ["ape", "apple"]. "ape" comes before "apple", which indicates that 'e' is a predecessor of 'p'. Therefore, there is a directed edge e -> p, and this dependency should be valid across all the words. In this way, we can build an adjacency list by comparing adjacent words. Can you think of an algorithm that is suitable to find a valid ordering?



# Hint 3

# We can use Topological Sort to ensure every node appears after its predecessor. Using DFS, we traverse the graph built from the adjacency list. A visited map tracks nodes in the current DFS path: False means not in the path, and True means in the path. If any DFS call returns True, it indicates a cycle and we return immediately. How do we extract the ordering from this DFS?



# Hint 4

# When we visit a node and its children and don't find a cycle, we mark the node as False in the map and append it to the result, treating this as a post-order traversal. If we find a cycle, we return an empty string; otherwise, we return the result list.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 37.7%


class Solution:
    def foreign_dictionary(self, words: List[str]) -> str:


sol = Solution()
words = ["z","o"] # Output "zo"
# words = ["hrn","hrf","er","enn","rfnn"] # Output "hernf"
# words = ["abc","ab"] # Output ""



print(sol.foreign_dictionary(words))
