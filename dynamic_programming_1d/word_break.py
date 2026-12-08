# Word Break
# Medium
# Topics
# Company Tags
# Hints

# Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of dictionary words.

# You are allowed to reuse words in the dictionary an unlimited number of times. You may assume all dictionary words are unique.

# Example 1:

# Input: s = "neetcode", wordDict = ["neet","code"]

# Output: true

# Explanation: Return true because "neetcode" can be split into "neet" and "code".

# Example 2:

# Input: s = "applepenapple", wordDict = ["apple","pen","ape"]

# Output: true

# Explanation: Return true because "applepenapple" can be split into "apple", "pen" and "apple". Notice that we can reuse words and also not use all the words.

# Example 3:

# Input: s = "catsincars", wordDict = ["cats","cat","sin","in","car"]

# Output: false

# Constraints:

# 1 <= s.length <= 200
# 1 <= wordDict.length <= 100
# 1 <= wordDict[i].length <= 20
# s and wordDict[i] consist of only lowercase English letters.



# Topics

# Array Hash Table String Dynamic Programming Trie Memoization


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(n * m * t) time and O(n) space, where n is the length of the string s, m is the number of words in wordDict, and t is the maximum length of any word in wordDict.



# Hint 1

# Try to think of this problem in terms of recursion, where we explore all possibilities. We iterate through the given string s, attempting to pick a word from wordDict that matches a portion of s, and then recursively continue processing the remaining string. Can you determine the recurrence relation and base condition?



# Hint 2

# The base condition is to return true if we reach the end of the string s. At each recursive call with index i iterating through s, we check all words in wordDict and recursively process the remaining string by incrementing i by the length of the matched word. If any recursive path returns true, we immediately return true. However, this solution is exponential. Can you think of an optimization? Maybe you should consider an approach that avoids repeated work.



# Hint 3

# We can avoid recalculating results for recursive calls by using memoization. Since we iterate with index i, we can use a hash map or an array of the same length as s to cache the results of recursive calls and prevent redundant computations.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 50.8%


import traceback
from typing import List


class Solution:
    def using_recur(self, s, wd):
        sl = len(s)
        ss = set(wd)
        im = {}
        
        """
        if a word cannot be found, we can expand previous groups, but cannot contract because we know the contracted words do not exist. Where to start the expansion. Previous group or first group or somewhere in between? All. All possibilities need to be explored.
        """

        # any subset cannot be longer than the longest word in dictionary
        # so we can remove those computations as well
        max_word_len = float('-inf')

        for w in wd:
            max_word_len = max(len(w), max_word_len)


        def dfs(i):
            if i == sl:
                return True
            
            if i in im:
                return im[i]
            
            for j in range(i, sl):
                if s[i:j+1] in ss and dfs(j+1):
                    im[i] = True
                    return True

            im[i] = False
            return False
        
        return recur(0)


    def word_break(self, s: str, wordDict: List[str]) -> bool:
        return self.using_recur(s, wordDict)


sol = Solution()

# (s, wordDict, expected)
tests = [
    ("neetcode", ["neet","code"], True),                     # example 1
    ("applepenapple", ["apple","pen","ape"], True),          # example 2: reuse "apple", skip "ape"
    ("catsincars", ["cats","cat","sin","in","car"], False),  # example 3: trailing "s" is left over
    ("a", ["a"], True),                                      # single char, exact match
    ("a", ["b"], False),                                     # single char, no match
    ("code", ["code"], True),                                # whole string is one word
    ("aaaa", ["a"], True),                                   # one word reused every time
    ("aaaaaaa", ["aa","aaa"], True),                         # 7 = 2+2+3
    ("aaaaaaa", ["aa","aaaa"], False),                       # only even pieces, odd length
    ("leetcode", ["leet","code"], True),
    ("cars", ["car","ca","rs"], True),                       # "car" leaves "s"; "ca"+"rs" works
    ("catsandog", ["cats","dog","sand","and","cat"], False), # every split leaves a dead end
    ("catsanddog", ["cats","dog","sand","and","cat"], True), # two valid splits
    ("pineapplepenapple", ["apple","pen","applepen","pine","pineapple"], True),
    ("abcd", ["a","abc","b","cd"], True),                    # greedy "abc" leaves "d"; "a"+"b"+"cd" works
    ("goalspecial", ["go","goal","goals","special"], True),  # "goals" leaves "pecial"; "goal" works
    ("bb", ["a","b","bbb","bbbb"], True),
    ("ab", ["abc"], False),                                  # word longer than s
    ("abc", ["ab","bc"], False),                             # words overlap but can't tile
    ("dogs", ["dog","s","gs"], True),
    ("aebbbbs", ["a","aeb","ebbbb","s","eb"], True),
    ("cbca", ["bc","ca"], False),                            # first char never matched
    ("ccbb", ["bc","cb"], False),                            # only the middle "cb" matches; the ends are left over
    ("a"*200, ["a"], True),                                  # max length
    ("a"*199 + "b", ["a","aa","aaa","aaaa","aaaaa","aaaaaa","aaaaaaa","aaaaaaaa","aaaaaaaaa","aaaaaaaaaa"], False), # classic blowup without memo: last char never matches
    ("a"*200, ["a"*20, "a"*19], True),                       # only long words: 200 = 20*10
    ("ab"*100, ["a","b"], True),
    ("ab"*100, ["ab","ba"], True),
    ("ab"*99 + "a", ["ab","ba"], False),                     # odd length, all words even
]

passed = 0
for s, wordDict, expected in tests:
    try:
        got = sol.word_break(s, wordDict)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    label = s if len(s) <= 30 else f'{s[:20]}... ({len(s)} chars)'
    words = wordDict if len(str(wordDict)) <= 60 else f'[{len(wordDict)} words]'
    print(f"{'PASS' if ok else 'FAIL'}  s={label!r} wordDict={words} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
