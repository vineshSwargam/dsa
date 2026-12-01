# Kth Largest Element in an Array
# Medium
# Topics
# Company Tags
# Hints

# Given an unsorted array of integers nums and an integer k, return the kth largest element in the array.

# By kth largest element, we mean the kth largest element in the sorted order, not the kth distinct element.

# Follow-up: Can you solve it without sorting?

# Example 1:

# Input: nums = [2,3,1,5,4], k = 2

# Output: 4

# Example 2:

# Input: nums = [2,3,1,1,5,5,4], k = 3

# Output: 4

# Constraints:

# 1 <= k <= nums.length <= 10000
# -1000 <= nums[i] <= 1000



# Topics

# Array Divide and Conquer Sorting Heap (Priority Queue) Quickselect


# Recommended Time & Space Complexity

# You should aim for a solution as good or better than O(nlogk) time and O(k) space, where n is the size of the input array, and k represents the rank of the largest number to be returned (i.e., the k-th largest element).



# Hint 1

# A naive solution would be to sort the array in descending order and return the k-th largest element. This would be an O(nlogn) solution. Can you think of a better way? Maybe you should think of a data structure which can maintain only the top k largest elements.



# Hint 2

# We can use a Min-Heap, which stores elements and keeps the smallest element at its top. When we add an element to the Min-Heap, it takes O(logk) time since we are storing k elements in it. Retrieving the top element (the smallest in the heap) takes O(1) time. How can this be useful for finding the k-th largest element?



# Hint 3

# The k-th largest element is the smallest element among the top k largest elements. This means we only need to maintain k elements in our Min-Heap to efficiently determine the k-th largest element. Whenever the size of the Min-Heap exceeds k, we remove the smallest element by popping from the heap. How do you implement this?



# Hint 4

# We initialize an empty Min-Heap. We iterate through the array and add elements to the heap. When the size of the heap exceeds k, we pop from the heap and continue. After the iteration, the top element of the heap is the k-th largest element.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 77.1%


from typing import List
import heapq
import random
import traceback


class Solution:
    def using_heap(self, nums, k):
        heap = nums
        heapq.heapify(heap)

        while len(heap) > k:
            heapq.heappop(heap)
        
        return heap[0]

    def find_kth_largest(self, nums: List[int], k: int) -> int:
        return self.using_heap(nums, k)


sol = Solution()

# run from the repo root: python3 -m priority_queue_or_heap.kth_largest_element_in_an_array
# (nums, k, expected)

rng = random.Random(11)
# 10,000 numbers using every value from -1000 to 1000: -1000..995 appear 5 times, 996..1000 appear 4 times
many = [(i % 2001) - 1000 for i in range(10000)]
rng.shuffle(many)
ascending = sorted(many)
descending = ascending[::-1]

tests = [
    ([2,3,1,5,4], 2, 4),                        # example 1
    ([2,3,1,1,5,5,4], 3, 4),                    # example 2: 5, 5, 4 - duplicates count
    ([3,2,1,5,6,4], 2, 5),                      # LeetCode example 1
    ([3,2,3,1,2,4,5,5,6], 4, 4),                # LeetCode example 2
    ([1], 1, 1),                                # one number
    ([5,5,5], 2, 5),                            # all the same: not "the 2nd distinct"
    ([7,1,9,3], 1, 9),                          # k = 1: the largest
    ([7,1,9,3], 4, 1),                          # k = length: the smallest
    ([-1,-5,-3], 2, -3),                        # negative numbers
    ([-1000,1000], 2, -1000),                   # value limits
    ([1,2,3,4,5,6], 3, 4),                      # sorted smallest first
    ([6,5,4,3,2,1], 3, 4),                      # sorted largest first
    ([0,0,1,1,2,2], 5, 0),                      # pairs of duplicates
    (many, 1, 1000),                            # 10,000 numbers: the largest
    (many, 20, 996),                            # 1000..996 appear 4 times each = 20 numbers
    (many, 21, 995),                            # the next one down
    (many, 10000, -1000),                       # k = length: the smallest
    (ascending, 5000, ascending[-5000]),        # 10,000 numbers already sorted
    (descending, 5000, ascending[-5000]),       # 10,000 numbers sorted largest first
    ([7] * 10000, 5000, 7),                     # 10,000 copies of one number
]

def show(nums):
    return str(nums) if len(nums) <= 10 else f"[{len(nums)} numbers]"

passed = 0
for nums, k, expected in tests:
    try:
        got = sol.find_kth_largest(nums[:], k)
        ok = got == expected
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        got, ok = f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})', False
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {show(nums)}, k={k} -> {got}" + ("" if ok else f"  expected {expected}"))

print(f"{passed}/{len(tests)} passed")
