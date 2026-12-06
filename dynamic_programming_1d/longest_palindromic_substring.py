# Longest Palindromic Substring
# Medium
# Topics
# Company Tags
# Hints

# Given a string s, return the longest substring of s that is a palindrome.

# A palindrome is a string that reads the same forward and backward.

# If there are multiple palindromic substrings that have the same length, return any one of them.

# Example 1:

# Input: s = "ababd"

# Output: "bab"

# Explanation: Both "aba" and "bab" are valid answers.

# Example 2:

# Input: s = "abbc"

# Output: "bb"

# Constraints:

# 1 <= s.length <= 1000
# s contains only digits and English letters.



# Topics

# Two Pointers String Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n^2) time and O(1) space, where n is the length of the given string.



# Hint 1

# A brute-force solution would be to check if every substring is a palindrome and return the maximum length among all the palindromic substring lengths. This would be an O(n^3) time solution. Can you think of a better way? Perhaps you should consider thinking in terms of the center of a palindrome.



# Hint 2

# Iterate over the string with index i and treat the current character as the center. For this character, try to extend outward to the left and right simultaneously, but only if both characters are equal. Update the result variable accordingly. How would you implement this? Can you consider both cases: even-length and odd-length palindromes?



# Hint 3

# Maintain two variables, resLen and res, which denote the length of the longest palindrome and the start index of that palindrome, respectively. At each index, you can create an odd-length palindrome starting at that index extending outward from both its left and right indices, i.e., i - 1 and i + 1. How can you find the even-length palindrome for this index?



# Hint 4

# For an even-length palindrome, consider expanding from indices i and i + 1. This two-pointer approach, extending from the center of the palindrome, will help find all palindromic substrings in the given string. Update the two result variables and return the substring starting at res with a length of resLen.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 55.2%


import random
import traceback


class Solution:
    def using_dp(self, s):
        sl = len(s)
        res = (0, 0)

        pali = [ [False for _ in range(sl)] for _ in range(sl)]

        for i in range(sl-1, -1, -1):
            for j in range(i, sl):
                if s[i] == s[j] and (j-i <= 2 or pali[i+1][j-1]):
                    pali[i][j] = True
                    res = (i, j) if j-i > res[1]-res[0] else res
                else:
                    pali[i][j] = False
        
        return s[res[0]:res[1]+1]


    def longest_palindrome(self, s: str) -> str:
        return self.using_dp(s)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.longest_palindromic_substring
# (s, expected length) - when there are ties, any one is accepted, so only the length is compared.
# What you return must also be a real piece of s (letters next to each other) and read the same backwards.
rng = random.Random(4)
random_ab = "".join(rng.choice("ab") for _ in range(1000))
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
random_any = "".join(rng.choice(letters) for _ in range(1000))

tests = [
    ("ababd", 3),                              # example 1: "bab" or "aba"
    ("abbc", 2),                               # example 2: "bb", even length
    ("a", 1),                                  # one letter
    ("ab", 1),                                 # nothing longer than 1: any single letter
    ("aa", 2),
    ("abc", 1),
    ("racecar", 7),                            # the whole string
    ("xracecary", 7),                          # odd length in the middle
    ("abba", 4),                               # even length, the whole string
    ("xabbay", 4),                             # even length in the middle
    ("cbbd", 2),
    ("aaaa", 4),                               # all the same, even count
    ("aaaaa", 5),                              # all the same, odd count
    ("abacdfgdcaba", 3),                       # "aba" at both ends; the reverse "abacd...dcaba" is a trap
    ("forgeeksskeegfor", 10),                  # "geeksskeeg"
    ("Aa", 1),                                 # upper and lower case are different letters
    ("1221", 4),                               # digits
    ("a1b1a", 5),
    ("noonracecar", 7),                        # a shorter one first, the longer one later
    ("abcbaxabccba", 7),                       # "cbaxabc" crosses the obvious pieces "abcba" (5) and "abccba" (6)
    ("a" * 1000, 1000),                        # max length, all the same
    ("ab" * 500, 999),                         # max length, alternating
    ("abc" * 333 + "a", 1),                    # max length, no palindrome longer than 1
    ("x" + "a" * 998 + "y", 998),              # max length, long run in the middle
    ("abcdefghij" * 100, 1),
    ("q" + "ab" * 249 + "a" + "ba" * 249 + "z", 997),   # one huge odd palindrome in the middle
    (random_ab, 21),                           # 1000 random a's and b's
    (random_any, 3),                           # 1000 random letters and digits
]

def is_good(s, got, expected_len):
    if not isinstance(got, str):
        return False, ""
    if got not in s:
        return False, f"  {got[:30]!r} is not a piece of s"
    if got != got[::-1]:
        return False, f"  {got[:30]!r} is not a palindrome"
    if len(got) != expected_len:
        return False, f"  length {len(got)}, expected length {expected_len}"
    return True, ""

def short(x):
    return repr(x) if not isinstance(x, str) or len(x) <= 20 else f"[string of length {len(x)}]"

passed = 0
for s, expected_len in tests:
    try:
        got = sol.longest_palindrome(s)
        ok, why = is_good(s, got, expected_len)
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok, why = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False, ""
    passed += ok
    shown = got if isinstance(got, str) and got.startswith("ERROR") else short(got)
    print(f"{'PASS' if ok else 'FAIL'}  {short(s)} -> {shown}{why}")

print(f"{passed}/{len(tests)} passed")
