# Word Ladder
# Hard
# Topics
# Company Tags
# Hints

# You are given two words, beginWord and endWord, and also a list of words wordList. All of the given words are of the same length, consisting of lowercase English letters, and are all distinct.

# Your goal is to transform beginWord into endWord by following the rules:

# You may transform beginWord to any word within wordList, provided that at exactly one position the words have a different character, and the rest of the positions have the same characters.
# You may repeat the previous step with the new word that you obtain, and you may do this as many times as needed.

# Return the minimum number of words within the transformation sequence needed to obtain the endWord, or 0 if no such sequence exists.

# Example 1:

# Input: beginWord = "cat", endWord = "sag", wordList = ["bat","bag","sag","dag","dot"]

# Output: 4

# Explanation: The transformation sequence is "cat" -> "bat" -> "bag" -> "sag".

# Example 2:

# Input: beginWord = "cat", endWord = "sag", wordList = ["bat","bag","sat","dag","dot"]

# Output: 0

# Explanation: There is no possible transformation sequence from "cat" to "sag" since the word "sag" is not in the wordList.

# Constraints:

# 1 <= beginWord.length <= 10
# 1 <= wordList.length <= 100



# Topics

# Hash Table String Breadth-First Search


# Recommended Time & Space Complexity

# You should aim for a solution with O((m ^ 2) * n) time and O((m ^ 2) * n) space, where n is the number of words and m is the length of the word.



# Hint 1

# Consider the given problem in terms of a graph, treating strings as nodes. Think of a way to build edges where two strings have an edge if they differ by a single character. A naive approach would be to consider each pair of strings and check whether an edge can be formed. Can you think of an efficient way? For example, consider a string hot and think about the strings that can be formed from it by changing a single letter.



# Hint 2

# To efficiently build edges, consider transforming each word into intermediate states by replacing one character with a wildcard, like *. For example, the word hot can be transformed into *ot, h*t, and ho*. These intermediate states act as "parents" that connect words differing by one character. For instance, *ot can connect to words like cot. For each word in the list, generate all possible patterns by replacing each character with * and store the word as a child of these patterns. We can run a BFS starting from the beginWord, visiting other words while avoiding revisiting by using a hash set.



# Hint 3

# When visiting a node during BFS, if the word matches the endWord, we immediately return true. Otherwise, we generate the pattern words that can be formed from the current word and attempt to visit the words connected to these pattern words. We add only unvisited words to the queue. If we exhaust all possibilities without finding the endWord, we return false.



# Company Tags

# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 63.6%


from typing import List
from itertools import product
import traceback
from collections import defaultdict, deque


class Solution:
    
    def iter_bfs(self, bw, ew, wl):
        def compare_word(w1, w2):
            diff = 0
            for i in range(len(w1)): # w1 and w2 are of same lengths always, per problem
                if w1[i] != w2[i]:
                    diff += 1
            
            return diff == 1
    
        if bw not in wl:
            wl.append(bw)

        adj = defaultdict(list)

        for i in range(len(wl)):
            for j in range(i+1, len(wl)):
                if compare_word(wl[i], wl[j]):
                    adj[wl[i]].append(wl[j])
                    adj[wl[j]].append(wl[i])

        q = deque([bw])
        visited = set()
        count = 0

        while q:
            count += 1
            for i in range(len(q)):
                cw = q.popleft() # cw is current word

                if cw in visited:
                    continue

                visited.add(cw)

                if cw == ew:
                    return count
                
                q.extend(adj[cw])
        
        return 0



    def ladder_length(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        return self.iter_bfs(beginWord, endWord, wordList)


sol = Solution()

# run from the repo root: python3 -m graph.word_ladder
# (beginWord, endWord, wordList, expected). The count includes beginWord and endWord,
# so "cat" -> "bat" -> "bag" -> "sag" is 4. 0 means endWord can't be reached.

# 100 ten-letter words in one long chain, each one letter away from the next and no shortcuts:
# every step bumps the next position (wrapping around) up by one letter
def chain():
    w = list("aaaaaaaaaa")
    words = []
    for i in range(100):
        k = i % 10
        w[k] = chr(ord(w[k]) + 1)
        words.append("".join(w))
    return words
chain_words = chain()

# every 3-letter word made of a, b, c, d (64 words): lots of routes, shortest is 3 changes
grid_words = ["".join(t) for t in product("abcd", repeat=3)]

# 100 words that are each one letter away from the start word
star_words = []
for pos in range(10):
    for ch in "bcdefghijk":
        star_words.append("a" * pos + ch + "a" * (9 - pos))

tests = [
    ("cat", "sag", ["bat","bag","sag","dag","dot"], 4),                     # example 1
    ("cat", "sag", ["bat","bag","sat","dag","dot"], 0),                     # example 2: "sag" isn't in the list
    ("hit", "cog", ["hot","dot","dog","lot","log","cog"], 5),               # hit -> hot -> dot -> dog -> cog
    ("hit", "cog", ["hot","dot","dog","lot","log"], 0),                     # same, but "cog" is missing
    ("hot", "dot", ["dot"], 2),                                             # one change
    ("a", "c", ["a","b","c"], 2),                                           # one-letter words: a -> c directly
    ("hot", "dog", ["hot","dog","dot"], 3),                                 # beginWord is also in the list
    ("ab", "cd", ["cd"], 0),                                                # two letters differ: no single step
    ("ab", "ba", ["bb","ba"], 3),                                           # ab -> bb -> ba
    ("hit", "cog", ["hot","dot","dog","cog","hig","hog"], 4),               # a shorter route exists: hit -> hot -> hog -> cog
    ("aaa", "ccc", ["aab","abb","bbb","bbc","bcc","ccc","aac","acc"], 4),   # long route (6 steps) vs short route: aaa -> aac -> acc -> ccc
    ("lost", "cost", ["most","fist","lust","cost"], 2),                     # end is one change away, ignore the rest
    ("talk", "tail", ["tall","tail","balk","ball","tale"], 3),              # talk -> tall -> tail; balk/ball are a dead end
    ("aaa", "ddd", grid_words, 4),                                          # 64 words, many routes: shortest is 3 changes
    ("aaaaaaaaaa", chain_words[-1], chain_words, 101),                      # max list, one long 100-step chain
    ("aaaaaaaaaa", chain_words[-1], chain_words[:50] + chain_words[51:], 0),  # same chain with one word removed
    ("aaaaaaaaaa", "aaaaakaaaa", star_words, 2),                            # 100 words all one step from the start
    ("aaaaaaaaaa", "zzzzzzzzzz", star_words, 0),                            # end not in the list
]

def show(words):
    return str(words) if len(words) <= 6 else f"[{len(words)} words]"

passed = 0
for begin, end, words, expected in tests:
    try:
        got = sol.ladder_length(begin, end, words[:])
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {begin} -> {end}, {show(words)} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
