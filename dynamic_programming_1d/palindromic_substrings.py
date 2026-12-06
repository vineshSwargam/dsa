# Palindromic Substrings
# Medium
# Topics
# Company Tags
# Hints

# Given a string s, return the number of substrings within s that are palindromes.

# A palindrome is a string that reads the same forward and backward.

# Example 1:

# Input: s = "abc"

# Output: 3

# Explanation: "a", "b", "c".

# Example 2:

# Input: s = "aaa"

# Output: 6

# Explanation: "a", "a", "a", "aa", "aa", "aaa". Note that different substrings are counted as different palindromes even if the string contents are the same.

# Constraints:

# 1 <= s.length <= 1000
# s consists of lowercase English letters.



# Topics

# Two Pointers String Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n^2) time and O(1) space, where n is the length of the given string.



# Hint 1

# A brute-force solution would be to check if every substring is a palindrome and return the total number of palindromic substrings. This would be an O(n^3) time solution. Can you think of a better way? Perhaps you should consider thinking in terms of the center of a palindrome.



# Hint 2

# Iterate over the string with index i and treat the current character as the center. For this character, try to extend outward to the left and right simultaneously, but only if both characters are equal. At each iteration, we increment the count of palindromes. How would you implement this? Can you consider both cases: even-length and odd-length palindromes?



# Hint 3

# Initialize a variable res to track the count of palindromes. At each index, create an odd-length palindrome starting at that index extending outward from both its left and right indices, i.e., i - 1 and i + 1. How can you find the even-length palindrome for this index?



# Hint 4

# For an even-length palindrome, consider expanding from indices i and i + 1. This two-pointer approach, extending from the center of the palindrome, will help find all palindromic substrings in the given string and return its count.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 78.3%


import random
import traceback


class Solution:
    def using_dp(self, s):
        sl = len(s)
        pali = [ [False for _ in range(sl)] for _ in range(sl)]
        res = 0

        for i in range(sl-1, -1, -1):
            for j in range(i, sl):
                if s[i] == s[j] and (j-i <= 2 or pali[i+1][j-1]):
                    pali[i][j] = True
                    res += 1
                else:
                    pali[i][j] = False
        return res

    def count_substrings(self, s: str) -> int:
        return self.using_dp(s)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.palindromic_substrings
# (s, expected) - the same letters at different positions count separately
rng = random.Random(8)
random_ab = "".join(rng.choice("ab") for _ in range(1000))
random_az = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(1000))

tests = [
    ("abc", 3),                                # example 1: just the single letters
    ("aaa", 6),                                # example 2: a, a, a, aa, aa, aaa
    ("a", 1),                                  # one letter
    ("ab", 2),
    ("aa", 3),                                 # a, a, aa
    ("aba", 4),                                # a, b, a, aba (odd length)
    ("abba", 6),                               # a, b, b, a, bb, abba (even length)
    ("aaaa", 10),                              # 4 + 3 + 2 + 1
    ("abab", 6),                               # aba and bab overlap
    ("racecar", 10),                           # 7 singles + cec, aceca, racecar
    ("abcba", 7),
    ("abccba", 9),
    ("aabaa", 9),                              # odd centre with even pieces inside it
    ("abcd", 4),                               # nothing longer than 1
    ("xyzzyx", 9),
    ("banana", 10),                            # anana, ana, nan, ana overlap
    ("noon", 6),
    ("abacaba", 12),                           # palindromes inside palindromes
    ("zzzzzz", 21),                            # 6 + 5 + 4 + 3 + 2 + 1
    ("leetcode", 9),                           # 8 singles + ee
    ("a" * 1000, 500500),                      # max length, every substring counts: 1000 * 1001 / 2
    ("ab" * 500, 250500),                      # max length, alternating: only odd lengths count
    ("abc" * 333 + "a", 1000),                 # max length, only single letters
    ("x" + "a" * 998 + "y", 498503),           # max length, one long run
    (random_ab, 2973),                         # 1000 random a's and b's
    (random_az, 1076),                         # 1000 random letters
]

def short(x):
    return repr(x) if len(x) <= 20 else f"[string of length {len(x)}]"

passed = 0
for s, expected in tests:
    try:
        got = sol.count_substrings(s)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(s)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
