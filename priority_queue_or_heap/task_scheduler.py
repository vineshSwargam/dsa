# Task Scheduler
# Medium
# Topics
# Company Tags
# Hints

# You are given an array of CPU tasks tasks, where tasks[i] is an uppercase english character from A to Z. You are also given an integer n.

# Each CPU cycle allows the completion of a single task, and tasks may be completed in any order.

# The only constraint is that identical tasks must be separated by at least n CPU cycles, to cooldown the CPU.

# Return the minimum number of CPU cycles required to complete all tasks.

# Example 1:

# Input: tasks = ["X","X","Y","Y"], n = 2

# Output: 5

# Explanation: A possible sequence is: X -> Y -> idle -> X -> Y.

# Example 2:

# Input: tasks = ["A","A","A","B","C"], n = 3

# Output: 9

# Explanation: A possible sequence is: A -> B -> C -> Idle -> A -> Idle -> Idle -> Idle -> A.

# Constraints:

# 1 <= tasks.length <= 10000
# 0 <= n <= 100



# Topics

# Array Hash Table Greedy Sorting Heap (Priority Queue) Counting


# Recommended Time & Space Complexity

# You should aim for a solution with O(m) time and O(1) space, where m is the size of the input array.



# Hint 1

# There are at most 26 different tasks, represented by A through Z. It is more efficient to count the frequency of each task and store it in a hash map or an array of size 26. Can you think of a way to determine which task should be processed first?



# Hint 2

# We should always process the most frequent task first. After selecting the most frequent task, we must ensure that it is not processed again until after n seconds, due to the cooldown condition. Can you think of an efficient way to select the most frequent task and enforce the cooldown? Perhaps you could use a data structure that allows for O(1) time to retrieve the maximum element and another data structure to cooldown the processed tasks.



# Hint 3

# We can use a Max-Heap to efficiently retrieve the most frequent task at any given instance. However, to enforce the cooldown period, we must temporarily hold off from reinserting the processed task into the heap. This is where a queue data structure comes in handy. It helps maintain the order of processed tasks. Can you implement this?



# Hint 4

# We start by calculating the frequency of each task and initialize a variable time to track the total processing time. The task frequencies are inserted into a Max-Heap. We also use a queue to store tasks along with the time they become available after the cooldown. At each step, if the Max-Heap is empty, we update time to match the next available task in the queue, covering idle time. Otherwise, we process the most frequent task from the heap, decrement its frequency, and if it's still valid, add it back to the queue with its next available time. If the task at the front of the queue becomes available, we pop it and reinsert it into the heap.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 64.4%


from typing import List
from collections import Counter, deque
import heapq
import random
import traceback


class Solution:
    def using_heap_round(self, tasks, n):
        freq = [0]*26
        for t in tasks:
            freq[ord(t)-65] += 1
        
        heap = []
        for f in freq:
            if f > 0:
                heap.append(-f)
        heapq.heapify(heap)

        cycles = 0
        while heap:
            batch = []
            for _ in range(min(n+1, len(heap))):
                batch.append(-heapq.heappop(heap))
            
            for c in batch:
                c -= 1
                if c > 0:
                    heapq.heappush(heap, -c)
            
            if not heap:
                cycles += len(batch)
            else:
                cycles += n+1 # counting idle cycles per n gap

        return cycles

    
    def using_heap_queue(self, tasks, n):
        freq = [0]*26
        for t in tasks:
            freq[ord(t)-65] += 1
        
        heap = []
        for f in freq:
            if f > 0:
                heap.append(-f)

        heapq.heapify(heap)
        q = deque([])

        cycle = 0
        while heap or q:
            cycle += 1
            if heap:
                f = -heapq.heappop(heap)-1
                if f > 0:
                    q.append((f, cycle+n))
            else:
                cycle = q[0][1]
            
            if q and q[0][1] == cycle:
                heapq.heappush(heap, -q.popleft()[0])

        return cycle


    def least_interval(self, tasks: List[str], n: int) -> int:
        # return self.using_heap_round(tasks, n)
        return self.using_heap_queue(tasks, n)


sol = Solution()

# run from the repo root: python3 -m priority_queue_or_heap.task_scheduler
# (tasks, n, expected)

rng = random.Random(17)
letters = [chr(ord("A") + i) for i in range(26)]
spread = [letters[i % 26] for i in range(10000)]             # 10,000 tasks spread over all 26 letters
rng.shuffle(spread)
half_a = ["A"] * 5000 + [letters[1 + i % 25] for i in range(5000)]    # 5000 A's, 5000 of everything else
rng.shuffle(half_a)
mostly_a = ["A"] * 6000 + [letters[1 + i % 25] for i in range(4000)]  # 6000 A's: not enough others to fill the gaps
rng.shuffle(mostly_a)

tests = [
    (["X","X","Y","Y"], 2, 5),                                  # example 1: X Y idle X Y
    (["A","A","A","B","C"], 3, 9),                              # example 2
    (["A","A","A","B","B","B"], 2, 8),                          # LeetCode: A B idle A B idle A B
    (["A","A","A","B","B","B"], 0, 6),                          # n = 0: no cooldown, just the number of tasks
    (["A","A","A","B","B","B"], 3, 10),                         # longer cooldown, more idles
    (["A","C","A","B","D","B"], 1, 6),                          # enough variety: no idles
    (["A"], 5, 1),                                              # one task: no waiting after the last one
    (["A","A","A","A"], 2, 10),                                 # only one kind: A idle idle A idle idle A idle idle A
    (["A","B","C","D","E","F"], 2, 6),                          # all different: no idles
    (["A","A","A","B","B","B","C","C","C"], 2, 9),              # three letters tied for most: A B C A B C A B C
    (["A","A","A","B","B","B","C","C","D","D"], 2, 10),         # the gaps fill up completely: no idles
    (["A","A","B"], 1, 3),                                      # A B A
    (["A","A","A"], 100, 203),                                  # max cooldown
    (["A"] * 10000, 100, 1009900),                              # 10,000 of one task, max cooldown: 9999 gaps of 101 + 1
    (spread, 2, 10000),                                         # 10,000 tasks over 26 letters: never idle
    (half_a, 1, 10000),                                         # 5000 A's and 5000 others: A ? A ? ... no idles
    (mostly_a, 1, 11999),                                       # 6000 A's: other tasks run out, so idles appear
    (spread, 100, 38800),                                       # only 26 letters but a cooldown of 100: idles again (384 gaps of 101 + 16)
]

def show(tasks):
    return "".join(tasks) if len(tasks) <= 12 else f"[{len(tasks)} tasks]"

passed = 0
for tasks, n, expected in tests:
    try:
        got = sol.least_interval(tasks[:], n)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {show(tasks)}, n={n} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
