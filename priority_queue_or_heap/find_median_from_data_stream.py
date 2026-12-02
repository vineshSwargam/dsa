# Find Median From Data Stream
# Hard
# Topics
# Company Tags
# Hints

# The median is the middle value in a sorted list of integers. For lists of even length, there is no middle value, so the median is the mean of the two middle values.

# For example:

# For arr = [1,2,3], the median is 2.
# For arr = [1,2], the median is (1 + 2) / 2 = 1.5

# Implement the MedianFinder class:

# MedianFinder() initializes the MedianFinder object.
# void addNum(int num) adds the integer num from the data stream to the data structure.
# double findMedian() returns the median of all elements so far.

# Example 1:

# Input:
# ["MedianFinder", "addNum", "1", "findMedian", "addNum", "3" "findMedian", "addNum", "2", "findMedian"]

# Output:
# [null, null, 1.0, null, 2.0, null, 2.0]

# Explanation:
# MedianFinder medianFinder = new MedianFinder();
# medianFinder.addNum(1);    // arr = [1]
# medianFinder.findMedian(); // return 1.0
# medianFinder.addNum(3);    // arr = [1, 3]
# medianFinder.findMedian(); // return 2.0
# medianFinder.addNum(2);    // arr[1, 2, 3]
# medianFinder.findMedian(); // return 2.0

# Constraints:

# -100,000 <= num <= 100,000
# At most 50,000 calls will be made to addNum and findMedian.
# findMedian will only be called after adding at least one integer to the data structure.



# Topics

# Two Pointers Design Sorting Heap (Priority Queue) Data Stream


# Recommended Time & Space Complexity

# You should aim for a solution with O(logn) time for addNum(), O(1) time for findMedian(), and O(n) space, where n is the current number of elements.



# Hint 1

# A naive solution would be to store the data stream in an array and sort it each time to find the median, resulting in O(nlogn) time for each findMedian() call. Can you think of a better way? Perhaps using a data structure that allows efficient insertion and retrieval of the median can make the solution more efficient.



# Hint 2

# If we divide the array into two parts, we can find the median in O(1) if the left half can efficiently return the maximum and the right half can efficiently return the minimum. These values determine the median. However, the process changes slightly if the total number of elements is odd — in that case, the median is the element from the half with the larger size. Can you think of a data structure which is suitable to implement this?



# Hint 3

# We can use a Heap (Max-Heap for the left half and Min-Heap for the right half). Instead of dividing the array, we store the elements in these heaps as they arrive in the data stream. But how can you maintain equal halves of elements in these two heaps? How do you implement this?



# Hint 4

# We initialize a Max-Heap and a Min-Heap. When adding an element, if the element is greater than the minimum element of the Min-Heap, we push it into the Min-Heap; otherwise, we push it into the Max-Heap. If the size difference between the two heaps becomes greater than one, we rebalance them by popping an element from the larger heap and pushing it into the smaller heap. This process ensures that the elements are evenly distributed between the two heaps, allowing us to retrieve the middle element or elements in O(1) time.



# Company Tags
# Seen this question in a real interview?
# Yes
# No
# Acceptance Rate
# 58.7%


import heapq
import random
import traceback


class MedianFinder:

    def __init__(self):
        self.lh = [] # left heap. max heap
        self.rh = [] # right heap. min heap
        

    def add_num(self, num: int) -> None:
        lhl = len(self.lh)
        rhl = len(self.rh)
        


        if lhl == rhl: # handles 0 lengths?

            # print('Same lengths', lhl)
            if not self.lh or num < self.rh[0]: # has to go left
                # print('Going Left Easy')
                heapq.heappush(self.lh, -num)
    
            else: # has to go right
                # but rhl will become lar than lhl, so must pop right into left first
                # print('Have to go right, popping right into left first')
                heapq.heappush(self.lh, -heapq.heappop(self.rh))
                heapq.heappush(self.rh, num)
    
        else: # can only mean lhl is greater

            # print('Left Length is greater', lhl, rhl)
            lessThanRight = (self.rh and num < self.rh[0])
            noRightAndLessThanLeft = (not self.rh and num < -self.lh[0])

            if lessThanRight or noRightAndLessThanLeft: # has to go left 
                # print('Have to go left, popping left into right first')
                # but lhl is gr than rhl, so pop left into right first
                heapq.heappush(self.rh, -heapq.heappop(self.lh))
                heapq.heappush(self.lh, -num)

            else: # rhl is smaller, and num is larger than lh, simply push to rh
                # print('Going right, easy')
                heapq.heappush(self.rh, num)


    def find_median(self) -> float:
        if (len(self.lh) + len(self.rh)) % 2 == 0: # even count
            return (-self.lh[0] + self.rh[0])/2
        else: # odd count
            return -self.lh[0]


# run from the repo root: python3 -m priority_queue_or_heap.find_median_from_data_stream
# each test is a list of calls: ("add", num) or ("med", expected)

def steps(nums, expected):
    # add each number, then check the median after it
    ops = []
    for x, m in zip(nums, expected):
        ops += [("add", x), ("med", m)]
    return ops

N = 25000                                     # 25,000 adds + 25,000 medians = 50,000 calls (the max)
rising = steps(range(1, N + 1), [(k + 1) / 2 for k in range(1, N + 1)])
falling = steps(range(N, 0, -1), [N - (k - 1) / 2 for k in range(1, N + 1)])
swing = steps([100000 if k % 2 else -100000 for k in range(1, N + 1)],
              [100000.0 if k % 2 else 0.0 for k in range(1, N + 1)])
zigzag_nums = [0] + [v for i in range(1, N // 2 + 1) for v in (i, -i)]       # 0, 1, -1, 2, -2, ...
zigzag = steps(zigzag_nums, [0.5 if k % 2 == 0 else 0.0 for k in range(1, len(zigzag_nums) + 1)])
rng = random.Random(7)
shuffled = list(range(49999))
rng.shuffle(shuffled)                          # 0..49,998 in random order: median is 24,999 at the end
shuffled_ops = [("add", x) for x in shuffled] + [("med", 24999.0)]

tests = [
    ("example 1", [("add", 1), ("med", 1.0), ("add", 3), ("med", 2.0), ("add", 2), ("med", 2.0)]),
    ("one number", [("add", 7), ("med", 7.0)]),
    ("two numbers: the mean", [("add", 1), ("add", 2), ("med", 1.5)]),
    ("zero", [("add", 0), ("med", 0.0)]),
    ("negatives", steps([-1, -4, -2], [-1.0, -2.5, -2.0])),
    ("all the same", steps([5, 5, 5, 5], [5.0, 5.0, 5.0, 5.0])),
    ("ascending", steps([1, 2, 3, 4, 5], [1.0, 1.5, 2.0, 2.5, 3.0])),
    ("descending", steps([5, 4, 3, 2, 1], [5.0, 4.5, 4.0, 3.5, 3.0])),
    ("new number lands in the middle", steps([10, 1, 5], [10.0, 5.5, 5.0])),
    ("value limits", steps([-100000, 100000, 100000], [-100000.0, 0.0, 100000.0])),
    ("big .5 mean", [("add", 99999), ("add", 100000), ("med", 99999.5)]),
    ("median asked twice in a row", [("add", 3), ("med", 3.0), ("med", 3.0), ("add", 1), ("med", 2.0), ("med", 2.0)]),
    ("numbers keep crossing the middle", steps([6, 10, 2, 6, 5, 0, 6, 3, 1, 0, 0],
                                               [6.0, 8.0, 6.0, 6.0, 6.0, 5.5, 6.0, 5.5, 5.0, 4.0, 3.0])),
    ("big then small", steps([100, 200, 300, -1, -2, -3, -4], [100.0, 150.0, 200.0, 150.0, 100.0, 49.5, -1.0])),
    ("duplicates around the middle", steps([2, 2, 1, 3, 2, 1, 3], [2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0])),
    ("25,000 rising", rising),
    ("25,000 falling", falling),
    ("25,000 swinging between limits", swing),
    ("25,000 zigzag around 0", zigzag),
    ("49,999 shuffled, median at end", shuffled_ops),
]

passed = 0
for name, ops in tests:
    why, meds = "", 0
    try:
        mf = MedianFinder()
        for step, op in enumerate(ops):
            if op[0] == "add":
                mf.add_num(op[1])
            else:
                meds += 1
                got = mf.find_median()
                if got is None or abs(got - op[1]) > 1e-5:
                    why = f"  call #{step + 1} find_median(): got {got}, expected {op[1]}"
                    break
        ok = why == ""
        shown = f"{len(ops)} calls, {meds} medians checked"
    except Exception as e:
        where = traceback.extract_tb(e.__traceback__)[-1]     # the line that actually raised
        ok, shown = False, f'ERROR {type(e).__name__}: {e}  (line {where.lineno}: {where.line})'
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {name} -> {shown}{why}")

print(f"{passed}/{len(tests)} passed")
