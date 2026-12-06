# Decode Ways
# Medium
# Topics
# Company Tags
# Hints

# A string consisting of uppercase english characters can be encoded to a number using the following mapping:

# 'A' -> "1"
# 'B' -> "2"
# ...
# 'Z' -> "26"

# To decode a message, digits must be grouped and then mapped back into letters using the reverse of the mapping above. There may be multiple ways to decode a message. For example, "1012" can be mapped into:

# "JAB" with the grouping (10 1 2)
# "JL" with the grouping (10 12)

# The grouping (1 01 2) is invalid because 01 cannot be mapped into a letter since it contains a leading zero.

# Given a string s containing only digits, return the number of ways to decode it. You can assume that the answer fits in a 32-bit integer.

# Example 1:

# Input: s = "12"

# Output: 2

# Explanation: "12" could be decoded as "AB" (1 2) or "L" (12).

# Example 2:

# Input: s = "01"

# Output: 0

# Explanation: "01" cannot be decoded because "01" cannot be mapped into a letter.

# Constraints:

# 1 <= s.length <= 100
# s consists of digits



# Topics

# String Dynamic Programming


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n) time and O(n) space, where n is the length of the given string.



# Hint 1

# The characters A through Z are mapped to the numbers from 1 to 26. A mapped number can have at most 2 digits. In the given string of digits, we can explore all possible decodings by combining one or two consecutive digits. Think of this in terms of a decision tree and explore all paths. Can you derive a recurrence relation for this?



# Hint 2

# Iterate over the string with index i. At each index, we have two choices: decode the current digit as a character with its mapped value, or combine the current digit with the next digit to form a two-digit value. The recurrence relation can be expressed as dfs(i + 1) + dfs(i + 2) where dfs is the recursive function. Also, consider edge cases, as not every two-digit number or a number with a leading zero is valid. How would you implement this?



# Hint 3

# A brute-force recursive solution would result in O(2^n) time complexity. Can you think of a better way? Perhaps you should consider the repeated work of calling the recursion multiple times with the same parameter values and find a way to avoid this. Also, can you think about the base condition of this recursive function?



# Hint 4

# The base condition is to return 1 if i goes out of bounds. If the current digit is '0', return 0, as no character maps to '0', making the string invalid. Use memoization to avoid repeated work by caching recursion results in an array or hash map and returning the stored value when the result is already calculated.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 47.6%


import random
import traceback


class Solution:
    def count(self, s):
        sl = len(s)
        ways = 0
        singles = 0
        prev = ''
        
        for i in range(sl-1, -1, -1):
            if s[i] == '0': # current is 0
                if i == 0 or prev == '0': # 0 is first element or back to back 0s
                    ways = 0
                    break
                prev = s[i]
                continue
            
            if prev == '0':
                if int(s[i]+'0') > 26: # invalid
                    ways = 0
                    break

                prev = s[i]
                if ways == 0:
                    ways = 1
                singles = 0
                continue

            if i == sl-1:
                singles = 1
                ways = 1
                prev = s[i]
                continue

            # check pairing
            # print('Pairing -', s[i], prev, int(s[i]+prev))
            if int(s[i]+prev) > 26:
                # cannot be paired with the singles, but makes all ways singles
                singles = ways
                prev = s[i]
                continue

            # w = 2, singles = 1
            # nw = 2 + 1 = 3
            # singles = 2
            ways += singles
            singles = ways - singles
            prev = s[i]

        return ways
            

    def num_decodings(self, s: str) -> int:
        return self.count(s)


sol = Solution()

# run from the repo root: python3 -m dynamic_programming_1d.decode_ways
# (s, expected)
rng = random.Random(6)
random_100 = "".join(rng.choice("3456789") if rng.random() < .7 else rng.choice("12") for _ in range(100))

tests = [
    ("12", 2),                                 # example 1: 1 2, 12
    ("01", 0),                                 # example 2: can't start with 0
    ("226", 3),                                # 2 2 6, 22 6, 2 26
    ("1012", 2),                               # 10 1 2, 10 12 (from the description)
    ("0", 0),                                  # a lone 0 is nothing
    ("10", 1),                                 # 0 only works as part of 10 or 20
    ("20", 1),
    ("30", 0),                                 # 30 is too big, and 0 alone is nothing
    ("301", 0),                                 # 30 is too big, and 0 alone is nothing
    ("27", 1),                                 # 27 is too big: only 2 7
    ("26", 2),                                 # 26 is the biggest pair that works
    ("11106", 2),                              # 1 1 10 6, 11 10 6
    ("100", 0),                                # 10 then a lone 0
    ("101", 1),                                # 10 1
    ("110", 1),                                # 1 10 (11 0 doesn't work)
    ("1201234", 3),
    ("2101", 1),                               # 2 10 1
    ("1111", 5),
    ("06", 0),                                 # "06" is not 6
    ("60", 0),
    ("230", 0),                                # a 0 after 3 kills everything
    ("2611055971756562", 4),
    ("123123", 9),                             # 3 ways for each "123"
    ("99", 1),
    ("9", 1),                                  # one digit
    ("123" * 10, 59049),                       # 3 ways for each of the 10 "123"s
    ("1" * 45, 1836311903),                    # longest run of 1s that still fits in 32 bits
    ("2" * 45, 1836311903),                    # same with 2s
    ("1" * 44 + "0", 701408733),               # the last 1 has to pair with the 0
    ("10" * 50, 1),                            # max length, every 0 forces its pair
    ("9" * 100, 1),                            # max length, nothing pairs
    ("27" * 50, 1),                            # max length, 27 never pairs
    ("1" * 40 + "9" * 60, 267914296),          # max length, the 9s add nothing
    ("9" * 55 + "1" * 45, 1836311903),
    ("26" * 30 + "0", 0),                      # long and valid until a 60 at the end
    ("3" + "1" * 40 + "30", 0),                # a 30 at the end kills everything
    (random_100, 819200),                      # 100 random digits, no 0s
]

def short(x):
    return repr(x) if len(x) <= 20 else f"[{len(x)} digits]"

passed = 0
for s, expected in tests:
    try:
        got = sol.num_decodings(s)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {short(s)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
