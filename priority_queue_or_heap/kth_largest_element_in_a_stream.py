# Kth Largest Element in a Stream
# Easy
# Topics
# Company Tags
# Hints

# Design a class to find the kth largest integer in a stream of values, including duplicates. E.g. the 2nd largest from [1, 2, 3, 3] is 3. The stream is not necessarily sorted.

# Implement the following methods:

# constructor(int k, int[] nums) Initializes the object given an integer k and the stream of integers nums.
# int add(int val) Adds the integer val to the stream and returns the kth largest integer in the stream.

# Example 1:

# Input:
# ["KthLargest", [3, [1, 2, 3, 3]], "add", [3], "add", [5], "add", [6], "add", [7], "add", [8]]

# Output:
# [null, 3, 3, 3, 5, 6]

# Explanation:
# KthLargest kthLargest = new KthLargest(3, [1, 2, 3, 3]);
# kthLargest.add(3);   // return 3
# kthLargest.add(5);   // return 3
# kthLargest.add(6);   // return 3
# kthLargest.add(7);   // return 5
# kthLargest.add(8);   // return 6

# Constraints:

# 1 <= k <= 1000
# 0 <= nums.length <= 1000
# -1000 <= nums[i] <= 1000
# -1000 <= val <= 1000
# There will always be at least k integers in the stream when you search for the kth integer.



# Topics

# Tree Design Binary Search Tree Heap (Priority Queue) Binary Tree Data Stream


# Recommended Time & Space Complexity

# You should aim for a solution with O(nlog(k + 1)) initialization time, O(log(k + 1)) time per add() call, and O(k) space. The total time is O((n + m)log(k + 1)), where n is the initial array length, m is the number of add() calls, and k is the rank of the largest number to track. These bounds assume the heap is trimmed during initialization as described in Hint 4.



# Hint 1

# A brute force solution would involve sorting the array in every time a number is added using add(), and then returning the k-th largest element. This would take O(m * nlogn) time, where m is the number of calls to add() and n is the total number of elements added. However, do we really need to track all the elements added, given that we only need the k-th largest element? Maybe you should think of a data structure which can maintain only the top k largest elements.



# Hint 2

# We can use a Min-Heap, which stores elements and keeps the smallest element at its top. When we add an element to the Min-Heap, it takes O(log(k + 1)) time since we are storing at most k elements in it before the insertion. Retrieving the top element (the smallest in the heap) takes O(1) time. How can this be useful for finding the k-th largest element?



# Hint 3

# The k-th largest element is the smallest element among the top k largest elements. This means we only need to maintain k elements in our Min-Heap to efficiently determine the k-th largest element. Whenever the size of the Min-Heap exceeds k, we remove the smallest element by popping from the heap. How do you implement this?



# Hint 4

# Start with an empty Min-Heap. Insert each initial value and, after each insertion, remove the smallest element if the heap size exceeds k. This keeps initialization to O(nlog(k + 1)) time and O(k) space. Apply the same insert-and-trim steps for each add() call, then return the heap's smallest element, which is the k-th largest element.



# Company Tags

# Meta
# 11
#  Google
# 6
#  Bloomberg
# 4
#  Tinder
# 4
#  Goldman Sachs
# 3
#  Amazon
# 2
#  Microsoft
# 2
#  Wells Fargo
# 2
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 61.7%

# Design a class to find the kth largest integer in a stream of values, including duplicates. E.g. the 2nd largest from [1, 2, 3, 3] is 3. The stream is not necessarily sorted.

# Implement the following methods:

# constructor(int k, int[] nums) Initializes the object given an integer k and the stream of integers nums.
# int add(int val) Adds the integer val to the stream and returns the kth largest integer in the stream.

# Example 1:

# Input:
# ["KthLargest", [3, [1, 2, 3, 3]], "add", [3], "add", [5], "add", [6], "add", [7], "add", [8]]

# Output:
# [null, 3, 3, 3, 5, 6]

from typing import List
from collections import deque
import random
import traceback
import heapq


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap) # because heapify returns none

        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        if len(self.heap) == self.k:
            heapq.heappushpop(self.heap, val)
        else:
            heapq.heappush(self.heap, val)
        
        return self.heap[0]
    


# run from the repo root: python3 -m priority_queue_or_heap.kth_largest_element_in_a_stream
# (k, nums, adds, expected). Each test makes a new KthLargest(k, nums), then calls add() for
# each value in adds; expected is what each add() should return, in order.

rng = random.Random(3)
start = list(range(1000))                 # 0..999 in a shuffled order
rng.shuffle(start)
rising = list(range(1000, 11000))         # 10,000 adds, each bigger than everything so far

# k = 1 means "the largest so far": random adds, so the answer is the running maximum
rand_adds = [rng.randint(-1000, 1000) for _ in range(10000)]
running_max, m = [], -10**9
for v in rand_adds:
    m = max(m, v)
    running_max.append(m)

tests = [
    (3, [1,2,3,3], [3,5,6,7,8], [3,3,3,5,6]),                 # example 1
    (1, [], [5,3,10,-1], [5,5,10,10]),                       # k = 1, start empty: the largest so far
    (3, [1,2], [3,4,0], [1,2,2]),                            # starts with fewer than k numbers
    (2, [5,5,5], [5,4,6], [5,5,5]),                          # duplicates count separately
    (2, [-1,-5,-3], [-2,-10,0], [-2,-2,-1]),                 # negative numbers
    (3, [10,9,8], [1,2,3], [8,8,8]),                         # small adds never change the answer
    (2, [1,2], [3,4,5], [2,3,4]),                            # every add is a new largest
    (4, [4,3,2], [1,5], [1,2]),                              # exactly k numbers after the first add
    (2, [7,1,9,3], [8], [8]),                                # nums aren't sorted
    (1, [-1000], [1000,-1000], [1000,1000]),                 # value limits
    (3, [1,1], [1,2,2,3], [1,1,1,2]),                        # duplicates, then bigger numbers push the answer up
    (1000, start, rising, [v - 999 for v in rising]),        # max k, 10,000 adds that each push the answer up
    (500, start, rising, [v - 499 for v in rising]),         # k = 500, same adds
    (1000, start, [-1000] * 10000, [0] * 10000),             # 10,000 adds smaller than everything: the answer stays 0
    (1, [], rand_adds, running_max),                         # 10,000 random adds, k = 1
]

def short(xs):
    return str(xs) if len(xs) <= 8 else f"[{len(xs)} values]"

passed = 0
for k, nums, adds, expected in tests:
    got, why = [], ""
    try:
        obj = KthLargest(k, nums[:])
        for step, val in enumerate(adds):
            got.append(obj.add(val))
            if got[-1] != expected[step]:
                why = f"  add({val}) was call #{step + 1}: got {got[-1]}, expected {expected[step]}"
                break
        ok = why == ""
        shown = short(got)
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        ok, shown = False, f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})'
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  k={k}, nums={short(nums)}, adds={short(adds)} -> {shown}{why}")

print(f"{passed}/{len(tests)} passed")
