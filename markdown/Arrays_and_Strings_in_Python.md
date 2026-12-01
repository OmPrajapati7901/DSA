# Arrays & Strings in Python

### A comprehensive, pattern-based guide to data structures and algorithms.

Learn to identify repeated work, select the appropriate technique, maintain invariants, and transform a brute-force solution into an efficient one. Arrays and strings are the foundation of hashing, two pointers, sliding window, prefix sum, binary search and dynamic programming.

### 1. Learning roadmap

![Figure 1](images/Arrays_and_Strings_in_Python/figure-01.png)

**Figure 01.** Learning progression from basic operations to advanced array and string patterns.

|**Level**|**Patterns to master**|
|---|---|
|Beginner|Traversal, counting, reversal, simulation|
|Intermediate|In-place modification, partitioning, sorting, two pointers|
|Intermediate–Advanced|Sliding window, prefix sum, Kadane|
|Advanced|Cyclic placement, Boyer–Moore, matrices, KMP|

**Guide contents:** Foundations (sections 1–4); 24 patterns (Parts I–IV); problem selection and Python pitfalls (Part V); complexity sheet, 50 problems, study plan and quiz (Part VI).

## 2. Arrays and strings

### 2.1 Arrays

An array is an ordered collection of elements accessed by index. In Python, a list is commonly used as a dynamic array.

```python
nums = [10, 20, 30, 40, 50]
nums[0]       # 10
nums[-1]      # 50
nums[1:4]     # [20, 30, 40]
nums[2] = 99
nums.append(60)
nums.pop()
```

![Figure 2](images/Arrays_and_Strings_in_Python/figure-02.png)

**Figure 02.** Positive and negative indexing: nums[2] = nums[-3] = 30.

### 2.2 Strings

A string is an immutable, ordered sequence of Unicode code points. Indexing and slicing work similarly to lists, but direct assignment to a character is not allowed.

```python
s = "PYTHON"
s[0]       # 'P'
s[-1]      # 'N'
s[1:4]     # 'YTH'
s[::-1]    # 'NOHTYP'
# s[0] = "J"  # TypeError
s = "J" + s[1:]
```

![Figure 3](images/Arrays_and_Strings_in_Python/figure-03.png)

**Figure 03.** A string behaves like a read-only character sequence.

### 2.3 Arrays vs. strings

|**Property**|**Python list**|**String**|
|---|---|---|
|Example|[1, 2, 3]|"abc"|
|Ordered / indexed|Yes|Yes|
|Mutable / in-place|Yes|No|
|Duplicates / slicing|Yes|Yes|
|Element types|Any Python objects|Unicode characters|

## 3. Time and space complexity

|**Operation**|**List**|**String**|
|---|---|---|
|Index access|O(1)|O(1)|
|Modify by index|O(1)|Not supported|
|Search one element|O(n)|O(n)|
|Append|O(1) amortized|O(n) concatenation|
|Insert/delete at beginning|O(n)|O(n)|
|Length|O(1)|O(1)|
|Slice k elements|O(k)|O(k)|
|Reverse via slicing|O(n)|O(n)|
|Sort|O(n log n)|O(n log n)|
|Copy / assignment|O(n) copy|O(1) assignment|

String assignment shares an immutable object; constructing a new string from its characters generally costs O(n).

![Figure 4](images/Arrays_and_Strings_in_Python/figure-04.png)

**Figure 04.** Illustrative complexity growth: logarithmic and linear algorithms scale better than quadratic algorithms; curves are schematic.

### Input constraints: rule of thumb

|**Input size**|**Typical acceptable complexity**|
|---|---|
|n ≤ 20|O(2ⁿ)|
|n ≤ 100|O(n³)|
|n ≤ 1,000|O(n²)|
|n ≤ 100,000|O(n log n) or O(n)|
|n ≥ 1,000,000|Prefer O(n) or better|

These are guidelines, not guaranteed runtime limits.

## 4. Master pattern recognition table

|**Problem signal**|**Pattern to consider**|
|---|---|
|Maximum, minimum, total|Linear traversal|
|Count occurrences|Frequency map / hashing|
|Modify without extra space|In-place modification|
|Remove values or duplicates|Read/write pointers|
|Reverse / check palindrome|Two pointers|
|Target pair in sorted array|Two pointers|
|Target pair in unsorted array|Hashing|
|Longest/shortest valid substring|Sliding window|
|Fixed-size consecutive segment|Fixed sliding window|
|Multiple range sums|Prefix sum|
|Subarray sum equals target|Prefix sum + hashing|
|Maximum contiguous subarray sum|Kadane|
|Maximum one-transaction profit|Running minimum|
|Numbers restricted to 1 through n|Cyclic placement / index marking|
|Frequency strictly greater than n/2|Boyer–Moore voting|
|Product except current element|Prefix and suffix|
|Rotate array|Reversal / modular indexing|
|Rearrange three categories|Dutch national flag|
|Merge overlapping ranges|Sorting + merging|
|Search sorted sequence|Binary search|
|Compare character compositions|Anagram / frequency counting|
|Group consecutive characters|Run-length encoding|
|Find a pattern inside text|KMP / string matching|
|Rotate or traverse a grid|Matrix manipulation|

## 01 Linear traversal and running state

**Difficulty:** Easy

### When to use

Examine each element while maintaining information about the elements already visited: maximum, minimum, total, count or second-largest value.

### General template

```python
state = initial_value
for num in nums:
    state = update(state, num)
return state
```

### Example: Find the maximum

```python
def find_max(nums):
    maximum = nums[0]
    for num in nums:
        maximum = max(maximum, num)
    return maximum
```

Assume a nonempty array.

![Figure 5](images/Arrays_and_Strings_in_Python/figure-05.png)

**Figure 05.** Array values and the running maximum after each element.

**Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** Keep only the state required to answer the problem.

**Practice:** 485. Max Consecutive Ones; 414. Third Maximum Number; 1295. Find Numbers with Even Number of Digits.

## 02 Frequency counting and hashing

**Difficulty:** Easy–Medium

### When to use

Frequency, duplicates, occurrence, unique, missing or matching values.

### General template

```python
from collections import Counter
freq = Counter(nums)
for num, count in freq.items():
    # Process frequency
    pass
```

### Example: Contains Duplicate

```python
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
```

![Figure 6](images/Arrays_and_Strings_in_Python/figure-06.png)

**Figure 06.** Frequency counting transforms the array into an element-to-count mapping.

**Complexity:** O(n) expected time; O(n) worst-case auxiliary space, or O(u) for u distinct values.

**Key insight:** Replace repeated linear searches with expected O(1) hash lookups.

**Practice:** 217. Contains Duplicate; 1. Two Sum; 349. Intersection of Two Arrays; 387. First Unique Character in a String.

## 03 In-place modification: read/write pointers

**Difficulty:** Easy–Medium

### When to use

Remove values or duplicates, move zeros, or compact an array while preserving relative order and using constant extra space.

The read pointer explores the array; write identifies the next location for a valid element.

### General template

```python
def compact(nums):
    write = 0
    for read in range(len(nums)):
        if is_valid(nums[read]):
            nums[write] = nums[read]
            write += 1
    return write
```

### Example: Move Zeroes

![Figure 7](images/Arrays_and_Strings_in_Python/figure-07.png)

**Figure 07.** Printable seven-step dry run: skip zeros, copy nonzero elements, then fill the remaining positions. Highlighted cells are finalized.

```python
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write] = nums[read]
            write += 1
    while write < len(nums):
        nums[write] = 0
        write += 1
```

## 03 Read/write pointers (continued)

**Variation: Remove duplicates from a sorted array**

```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```

For [1, 1, 2, 2, 3], return 3; the valid portion is nums[:3] = [1, 2, 3].

**Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** Invariant: everything before write is already part of the final result.

**Practice:** 283. Move Zeroes; 26. Remove Duplicates from Sorted Array; 27. Remove Element; 80. Remove Duplicates from Sorted Array II.

## 04 Reversal and opposite-direction two pointers

**Difficulty:** Easy

### When to use

Process both ends of a sequence: reversal, symmetry and sorted pair problems.

### General template

```python
left, right = 0, len(nums) - 1
while left < right:
    # Process nums[left] and nums[right]
    left += 1
    right -= 1
```

### Example: Reverse an array in-place

![Figure 8](images/Arrays_and_Strings_in_Python/figure-08.png)

**Figure 08.** Swap the outermost pair, move inward, and repeat until the pointers meet.

```python
def reverse_array(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
```

Python: nums.reverse() modifies in-place; nums[::-1] creates a reversed copy.

### Variation: Two Sum on a sorted array

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return []
```

**Complexity:** O(n) time, O(1) auxiliary space. **Key insight:** Ordering tells you which pointer can safely move.

**Practice:** 344. Reverse String; 167. Two Sum II; 11. Container With Most Water; 15. 3Sum.

## 05 Array rotation

**Difficulty:** Medium

### When to use

Elements shift left or right, wrap around or need circular indexing. For right rotation: newIndex = (i + k) mod n. Example: [1,2,3,4,5,6,7], k=3.

### Optimal approach: Three reversals

![Figure 9](images/Arrays_and_Strings_in_Python/figure-09.png)

**Figure 09.** Three reversals rotate an array without another array.

```python
def rotate(nums, k):
    n = len(nums)
    if n == 0:
        return
    k %= n
    def reverse(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)
```

### Simpler Python solution

```python
def rotate_simple(nums, k):
    if not nums:
        return
    k %= len(nums)
    nums[:] = nums[-k:] + nums[:-k]
```

Slice assignment modifies the original list; rebinding nums does not. **Complexity:** Three reversals: O(n) time, O(1) space. Slicing: O(n) additional space. **Key insight:** Reverse segments or use modular indices. **Practice:** 189. Rotate Array; 61. Rotate List; 796. Rotate String.

## 06 Partitioning: Dutch national flag

**Difficulty:** Medium

### When to use

Divide elements into categories, often relative to a pivot. Sort an array containing only 0, 1, 2 without general sorting.

### Example: Sort Colors

Input: [2, 0, 2, 1, 1, 0]. Maintain low, mid and high.

![Figure 10](images/Arrays_and_Strings_in_Python/figure-10.png)

**Figure 10.** Four regions: zeros, ones, unprocessed values and twos.

```python
def sort_colors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
```

|**Region**|**Contains**|
|---|---|
|[0, low)|Only zeros|
|[low, mid)|Only ones|
|[mid, high]|Unprocessed|
|(high, n)|Only twos|

**Critical mistake:** Do not increment mid after swapping with high; the incoming value has not been examined. **Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** Maintain regions with known properties.

**Practice:** 75. Sort Colors; 905. Sort Array By Parity; 2161. Partition Array According to Given Pivot.

## 07 Cyclic placement and index mapping

**Difficulty:** Medium

### When to use

Values have a known range (often 1 through n). Find missing or duplicate values or the first missing positive. For a value v in 1 through n, correctIndex = v - 1.

### Example: Find disappeared numbers

![Figure 11](images/Arrays_and_Strings_in_Python/figure-11.png)

**Figure 11.** Place each value at its intended index; mismatches reveal missing values 5 and 6.

```python
def find_disappeared_numbers(nums):
    i = 0
    while i < len(nums):
        correct = nums[i] - 1
        if nums[i] != nums[correct]:
            nums[i], nums[correct] = nums[correct], nums[i]
        else:
            i += 1
    return [
        i + 1
        for i in range(len(nums))
        if nums[i] != i + 1
    ]
```

Each swap places at least one value in its correct position, giving a linear bound despite repeated swaps. This implementation assumes values in [1, n]. Guard against invalid indices for other ranges.

**Complexity:** O(n) time, O(1) auxiliary space excluding output.

**Key insight:** A value tells you its correct index.

**Practice:** 448. Find All Numbers Disappeared in an Array; 268. Missing Number; 442. Find All Duplicates in an Array; 41. First Missing Positive.

## 08 Sliding window

**Difficulty:** Medium

### When to use

A contiguous subarray or substring with conditions involving length, sum or character composition.

|**Fixed-size window**|**Variable-size window**|
|---|---|
|Exactly k elements|Window size changes|
|Maximum sum / average of k elements|Longest or shortest valid segment|
|Add one, remove one|Expand and shrink|

### Example A: Maximum sum of a subarray of size k

![Figure 12](images/Arrays_and_Strings_in_Python/figure-12.png)

**Figure 12.** A fixed window of size 3 slides across the array; maximum sum is 9.

```python
def max_window_sum(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid window size")
    window_sum = sum(nums[:k])
    best = window_sum
    for right in range(k, len(nums)):
        window_sum += nums[right]
        window_sum -= nums[right - k]
        best = max(best, window_sum)
    return best
```

**Complexity:** O(n) time; O(k) temporary space for the slice. Use sum(nums[i] for i in range(k)) for O(1) auxiliary space.

## 08 Sliding window (continued)

### Example B: Longest substring without repeating characters

```python
def longest_unique_substring(s):
    seen = set()
    left = 0
    best = 0
    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best
```

![Figure 13](images/Arrays_and_Strings_in_Python/figure-13.png)

**Figure 13.** Eight-step variable-window dry run: expand right; on a repeat, shrink from left. Maximum length is 3.

Both pointers advance at most n times. Nested while loops do not necessarily mean quadratic time. A sum-based variable window may fail with negative numbers because validity is no longer monotonic.

**Complexity:** O(n) expected time; O(min(n, alphabet size)) auxiliary space.

**Key insight:** Reuse work across overlapping segments.

**Practice:** 643. Maximum Average Subarray I; 3. Longest Substring Without Repeating Characters; 209. Minimum Size Subarray Sum; 76. Minimum Window Substring.

## 09 Prefix sum

**Difficulty:** Easy–Medium

### When to use

Repeated range sums, target-sum subarrays, or information about everything before an index. P[0] = 0; P[i+1] = P[i] + nums[i]. Inclusive RangeSum(L,R) = P[R+1] - P[L].

![Figure 14](images/Arrays_and_Strings_in_Python/figure-14.png)

**Figure 14.** Array indices 1 through 3: subtract P[1] from P[4].

### Example A: Range sum query

```python
class NumArray:
    def __init__(self, nums):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)
    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]
arr = NumArray([2, 4, 1, 3, 6])
arr.sumRange(1, 3)  # 8
arr.sumRange(0, 4)  # 16
```

O(n) preprocessing and space; O(1) per query.

### Example B: Count subarrays with sum k

A previous prefix sum equal to current - k identifies a subarray with sum k.

```python
def subarray_sum(nums, k):
    freq = {0: 1}
    current = count = 0
    for num in nums:
        current += num
        count += freq.get(current - k, 0)
        freq[current] = freq.get(current, 0) + 1
    return count
```

## 09 Prefix sum (continued)

Dry run for nums = [1, 2, 1, 2], k = 3:

|**Element**|**Prefix sum**|**Needed prefix**|**Total count**|
|---|---|---|---|
|1|1|-2|0|
|2|3|0|1|
|1|4|1|2|
|2|6|3|3|

**Complexity:** O(n) expected time, O(n) auxiliary space for the target-sum algorithm.

**Key insight:** Unlike standard sum-based sliding windows, prefix sum + hashing works with positive, zero and negative integers.

**Practice:** 303. Range Sum Query – Immutable; 560. Subarray Sum Equals K; 525. Contiguous Array; 724. Find Pivot Index.

## 10 Prefix and suffix computation

**Difficulty:** Medium

**When to use**

Result at index i depends on all elements to its left and right.

**Example: Product of Array Except Self**

Input: [1, 2, 3, 4]. Output: [24, 12, 8, 6]. No division.

![Figure 15](images/Arrays_and_Strings_in_Python/figure-15.png)

**Figure 15.** Multiply each element’s exclusive left and exclusive right products.

```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result
```

The solution handles zeros naturally.

**Complexity:** O(n) time, O(1) auxiliary space excluding output.

**Key insight:** Separate information from the left and right.

**Practice:** 238. Product of Array Except Self; 724. Find Pivot Index; 42. Trapping Rain Water; 2012. Sum of Beauty in the Array.

## 11 Kadane's algorithm

**Difficulty:** Medium

### When to use

Maximum sum of a nonempty contiguous subarray.

At each position choose between extending the previous subarray and starting fresh. current[i] = max(nums[i], current[i-1] + nums[i]); best[i] = max(best[i-1], current[i]).

**Example: Maximum Subarray**

![Figure 16](images/Arrays_and_Strings_in_Python/figure-16.png)

**Figure 16.** Best subarray: [4, -1, 2, 1]; maximum sum = 6. Current is the best sum ending at each position.

```python
def max_subarray(nums):
    current = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        current = max(nums[i], current + nums[i])
        best = max(best, current)
    return best
```

Assume a nonempty array. For [-5, -2, -8], the answer is -2, not 0. Initializing best to zero incorrectly permits an empty subarray.

**Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** A negative accumulated sum cannot improve a future maximum, so discard it.

**Practice:** 53. Maximum Subarray; 918. Maximum Sum Circular Subarray; 152. Maximum Product Subarray (track both maximum and minimum).

## 12 Running minimum and maximum difference

**Difficulty:** Easy–Medium

### When to use

Maximize the difference between two values while preserving their order.

**Example: Best Time to Buy and Sell Stock**

Buy one day and sell on a later day.

![Figure 17](images/Arrays_and_Strings_in_Python/figure-17.png)

**Figure 17.** Track the minimum price before each possible selling day; maximum profit is 5.

```python
def max_profit(prices):
    min_price = float("inf")
    best_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        best_profit = max(best_profit, price - min_price)
    return best_profit
```

**Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** Keep the best compatible starting position seen so far.

**Practice:** 121. Best Time to Buy and Sell Stock; 2016. Maximum Difference Between Increasing Elements; 1014. Best Sightseeing Pair.

## 13 Boyer–Moore majority voting

**Difficulty:** Medium

### When to use

An element is guaranteed to occur strictly more than n/2 times.

Cancellation principle: different elements cancel each other. A true majority cannot be eliminated by all other elements combined.

![Figure 18](images/Arrays_and_Strings_in_Python/figure-18.png)

**Figure 18.** Track the candidate and its vote count; final candidate = 2.

```python
def majority_element(nums):
    candidate = None
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        if num == candidate:
            count += 1
        else:
            count -= 1
    return candidate
```

### If a majority is not guaranteed

```python
def verified_majority(nums):
    candidate = majority_element(nums)
    if nums.count(candidate) > len(nums) // 2:
        return candidate
    return None
```

**Complexity:** O(n) time, O(1) auxiliary space.

**Key insight:** Verify the candidate if a majority is not guaranteed.

**Practice:** 169. Majority Element; 229. Majority Element II (generalizes to n/3).

## 14 Sorting as preprocessing

**Difficulty:** Medium

### When to use

Original order does not matter, and the problem involves pairs, triplets, intervals, grouping or adjacent comparisons.

### Example: Merge Intervals

Input: [[1,3], [2,6], [8,10], [9,12]].

![Figure 19](images/Arrays_and_Strings_in_Python/figure-19.png)

**Figure 19.** After sorting by start, overlapping intervals can be merged in one traversal.

```python
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged
```

Sorting destroys original order. Preserve original indices if needed.

**Complexity:** O(n log n) time; O(n) worst-case auxiliary space for Python sorting, plus output. **Key insight:** Paying for sorting can eliminate quadratic pairwise comparisons.

**Practice:** 56. Merge Intervals; 15. 3Sum; 435. Non-overlapping Intervals; 179. Largest Number.

## 15 Binary search on arrays

**Difficulty:** Easy–Medium

### When to use

Sorted input or a monotonic condition that eliminates half the remaining search space.

### General template

```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

![Figure 20](images/Arrays_and_Strings_in_Python/figure-20.png)

**Figure 20.** Find 23 by successively narrowing the candidate range.

### Python built-in binary search

```python
from bisect import bisect_left, bisect_right
nums = [1, 2, 2, 2, 5]
bisect_left(nums, 2)   # 1
bisect_right(nums, 2)  # 4
```

The difference between the right and left insertion positions counts occurrences.

**Complexity:** O(log n) time, O(1) auxiliary space.

**Key insight:** Use ordering to halve the remaining search space.

**Practice:** 704. Binary Search; 35. Search Insert Position; 33. Search in Rotated Sorted Array; 34. Find First and Last Position of Element in Sorted Array.

## 16 Matrix traversal and manipulation

**Difficulty:** Medium

### When to use

Two-dimensional arrays: visit each cell, rotate, or traverse a spiral.

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rows, cols = len(matrix), len(matrix[0])
for r in range(rows):
    for c in range(cols):
        print(matrix[r][c])
```

Assumes a nonempty rectangular matrix.

### Example A: Rotate a square matrix 90° clockwise

![Figure 21](images/Arrays_and_Strings_in_Python/figure-21.png)

**Figure 21.** Transpose, then reverse each row for clockwise in-place rotation.

```python
def rotate_matrix(matrix):
    n = len(matrix)
    # Transpose
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = (
                matrix[c][r], matrix[r][c]
            )
    # Reverse each row
    for row in matrix:
        row.reverse()
```

**Complexity:** O(n²) time, O(1) auxiliary space.

## 16 Matrix traversal (continued)

**Example B: Spiral matrix traversal**

![Figure 22](images/Arrays_and_Strings_in_Python/figure-22.png)

**Figure 22.** Shrink the four boundaries after processing each matrix side.

```python
def spiral_order(matrix):
    if not matrix or not matrix[0]:
        return []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result
```

**Complexity:** O(m × n) time, O(1) auxiliary space excluding output.

**Key insight:** Track rows, columns and boundaries carefully.

**Practice:** 48. Rotate Image; 54. Spiral Matrix; 73. Set Matrix Zeroes; 59. Spiral Matrix II; 240. Search a 2D Matrix II.

## 17 String construction and manipulation

**Difficulty:** Easy

### When to use

Modify, reverse, clean, format or reconstruct strings.

|**Operation**|**Example**|**Result**|
|---|---|---|
|Split|"a b c".split()|['a', 'b', 'c']|
|Join|"-".join(["a", "b"])|"a-b"|
|Strip|" abc ".strip()|"abc"|
|Lowercase|"ABC".lower()|"abc"|
|Replace|"abc".replace("a", "x")|"xbc"|
|Reverse|"abc"[::-1]|"cba"|
|Check digit|"5".isdigit()|True|
|Check alphabet|"a".isalpha()|True|
|Check alphanumeric|"a1".isalnum()|True|

### Example: Reverse Words in a String

```python
def reverse_words(s):
    words = s.split()
    words.reverse()
    return " ".join(words)
```

![Figure 23](images/Arrays_and_Strings_in_Python/figure-23.png)

**Figure 23.** Split, transform and join is a reusable word-level pattern.

## 17 String construction (continued)

**Avoid expensive repeated concatenation**

```python
# Potentially inefficient
result = ""
for ch in s:
    result += ch
```

```python
# Preferred
result = []
for ch in s:
    result.append(ch)
answer = "".join(result)
```

Repeated concatenation can take O(n²) time because strings are immutable, although some Python implementations optimize some cases. List accumulation plus join provides a reliable linear-time pattern.

**Complexity:** Reverse words: O(n) time and O(n) auxiliary space.

**Key insight:** Accumulate fragments, then join once.

**Practice:** 151. Reverse Words in a String; 557. Reverse Words in a String III; 1768. Merge Strings Alternately; 58. Length of Last Word.

## 18 Anagrams and character frequency

**Difficulty:** Easy–Medium

### When to use

Compare strings that contain the same characters in different arrangements, or group words by composition.

### Example A: Valid Anagram

![Figure 24](images/Arrays_and_Strings_in_Python/figure-24.png)

**Figure 24.** Character order is irrelevant when comparing anagrams.

```python
from collections import Counter
```

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)
```

Expected O(n) time, O(u) auxiliary space, where u is distinct characters.

### Fixed-size frequency array

For lowercase English letters, index = ord(ch) - ord("a").

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    freq = [0] * 26
    for a, b in zip(s, t):
        freq[ord(a) - ord("a")] += 1
        freq[ord(b) - ord("a")] -= 1
    return all(count == 0 for count in freq)
```

O(1) auxiliary space for a fixed alphabet of 26 letters.

## 18 Anagrams (continued)

### Example B: Group Anagrams

```python
from collections import defaultdict
```

```python
def group_anagrams(strs):
    groups = defaultdict(list)
    for word in strs:
        key = tuple(sorted(word))
        groups[key].append(word)
    return list(groups.values())
```

![Figure 25](images/Arrays_and_Strings_in_Python/figure-25.png)

**Figure 25.** Each anagram group shares the same canonical representation.

For m words of maximum length k, sorting costs O(m × k log k) for k ≥ 2. A 26-count frequency tuple reduces expected time to O(m × k) for lowercase English letters and k ≥ 1.

**Complexity:** Anagram comparison: O(n) expected time, O(u) space; constant space for a fixed alphabet.

**Key insight:** Compare frequency or a canonical key, not original order.

**Practice:** 242. Valid Anagram; 49. Group Anagrams; 438. Find All Anagrams in a String; 567. Permutation in String.

## 19 Palindrome detection

**Difficulty:** Easy–Medium

### When to use

A palindrome reads the same forward and backward: racecar, madam, abba.

### Approach A: Opposite-direction two pointers

![Figure 26](images/Arrays_and_Strings_in_Python/figure-26.png)

**Figure 26.** Compare corresponding characters from both ends until the pointers meet.

### Example: Valid Palindrome

Ignore punctuation, spaces and case.

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```

O(n) time, O(1) auxiliary space. This follows the usual ASCII-oriented coding-problem interpretation of case-insensitivity.

## 19 Palindrome detection (continued)

### Approach B: Expand around center

Use for longest palindromic substring or counting all palindromic substrings. Every palindrome has an odd or even center.

![Figure 27](images/Arrays_and_Strings_in_Python/figure-27.png)

**Figure 27.** Odd-length and even-length centers: expand symmetrically in both directions.

### Example: Longest Palindromic Substring

```python
def longest_palindrome(s):
    start, end = 0, 0
    def expand(left, right):
        while (
            left >= 0
            and right < len(s)
            and s[left] == s[right]
        ):
            left -= 1
            right += 1
        return left + 1, right
    for i in range(len(s)):
        for left, right in (
            expand(i, i), expand(i, i + 1)
        ):
            if right - left > end - start:
                start, end = left, right
    return s[start:end]
```

For "babad", a valid answer is "bab" or "aba".

**Complexity:** O(n²) time, O(1) auxiliary space excluding returned substring.

**Key insight:** Exploit symmetry around a center.

**Practice:** 125. Valid Palindrome; 680. Valid Palindrome II; 5. Longest Palindromic Substring; 647. Palindromic Substrings.

## 20 Run-length encoding and consecutive groups

**Difficulty:** Medium

### When to use

Compress strings, count adjacent repeated characters or process consecutive equal groups.

**Example: String Compression**

![Figure 28](images/Arrays_and_Strings_in_Python/figure-28.png)

**Figure 28.** Replace each consecutive group with its character and count, omitting count when it is one.

```python
def compress(chars):
    read = 0
    write = 0
    while read < len(chars):
        ch = chars[read]
        count = 0
        while read < len(chars) and chars[read] == ch:
            read += 1
            count += 1
        chars[write] = ch
        write += 1
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1
    return write
```

**Complexity:** O(n) time; O(1) pointer space, O(log n) temporary space for str(count).

**Key insight:** Process one complete group rather than every character independently.

**Practice:** 443. String Compression; 38. Count and Say; 1759. Count Number of Homogenous Substrings; 1446. Consecutive Characters.

## 21 String mapping and bijection

**Difficulty:** Easy–Medium

### When to use

Check whether two strings follow the same structural pattern, even if actual characters differ.

### Example: Isomorphic Strings

s = "egg", t = "add". A valid mapping is e → a and g → d.

![Figure 29](images/Arrays_and_Strings_in_Python/figure-29.png)

**Figure 29.** A bijection requires both forward and reverse consistency.

```python
def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    forward = {}
    backward = {}
    for a, b in zip(s, t):
        if a in forward and forward[a] != b:
            return False
        if b in backward and backward[b] != a:
            return False
        forward[a] = b
        backward[b] = a
    return True
```

**Complexity:** O(n) expected time, O(u) auxiliary space.

**Key insight:** A forward dictionary enforces consistency; a reverse dictionary prevents two characters from mapping to the same one.

**Practice:** 205. Isomorphic Strings; 290. Word Pattern; 890. Find and Replace Pattern.

## 22 String matching: KMP algorithm

**Difficulty:** Medium–Hard

### When to use

Find a pattern inside larger text, particularly when repeated characters cause unnecessary comparisons. Brute force tries every possible starting index, taking O(nm) worst-case time for text length n and pattern length m. Knuth–Morris–Pratt preprocesses the pattern to avoid redundant comparisons.

### Longest proper prefix that is also a suffix (LPS)

![Figure 30](images/Arrays_and_Strings_in_Python/figure-30.png)

**Figure 30.** LPS describes how many matched characters can be retained after a mismatch.

|**Prefix processed**|**Longest proper prefix also suffix**|**LPS**|
|---|---|---|
|a|None|0|
|ab|None|0|
|aba|a|1|
|abab|ab|2|
|ababa|aba|3|
|ababac|None|0|
|ababaca|a|1|

### Step 1: Build LPS

```python
def build_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps
```

## 22 KMP (continued)

### Step 2: Search the text

```python
def kmp_search(text, pattern):
    if not pattern:
        return 0
    lps = build_lps(pattern)
    i = 0  # Text pointer
    j = 0  # Pattern pointer
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return -1
```

```python
kmp_search("ababcabcabababd", "ababd")  # 10
```

![Figure 31](images/Arrays_and_Strings_in_Python/figure-31.png)

**Figure 31.** KMP preserves the longest compatible prefix rather than restarting. The fallback aligns the next pattern character with the mismatched text character.

Python built-in alternative: text.find(pattern). In practical applications prefer the built-in unless implementing string matching is required.

**Complexity:** O(n + m) time, O(m) auxiliary space.

**Key insight:** Reuse the already matched prefix using LPS.

**Practice:** 28. Find the Index of the First Occurrence in a String; 459. Repeated Substring Pattern; 214. Shortest Palindrome; 1392. Longest Happy Prefix.

## 23 Subsequence matching

**Difficulty:** Easy–Medium

### When to use

Match elements in original order while allowing gaps. Distinguish subarray, substring, subsequence and subset.

![Figure 32](images/Arrays_and_Strings_in_Python/figure-32.png)

**Figure 32.** Subarray/substring: contiguous and ordered. Subsequence: order preserved, gaps allowed. Subset: selection without an ordering requirement.

### Example: Is Subsequence

Determine whether s = "ace" is a subsequence of t = "abcde".

```python
def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)
```

**Complexity:** O(n) time for n = len(t), O(1) auxiliary space.

**Key insight:** Advance the pointer only on a match. Greedy matching works for simple checks; optimization over multiple subsequences may require dynamic programming.

**Practice:** 392. Is Subsequence; 524. Longest Word in Dictionary through Deleting; 1143. Longest Common Subsequence.

## 24 Simulation and carry propagation

**Difficulty:** Easy–Medium

### When to use

Follow explicit operation rules: arithmetic, carry handling, transformations or movement.

### Example: Plus One

Add one to an array representing a decimal integer without converting the entire number.

![Figure 33](images/Arrays_and_Strings_in_Python/figure-33.png)

**Figure 33.** Process digits right to left, propagating the carry until it disappears.

```python
def plus_one(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits
```

### General carry template

```python
total = digit1 + digit2 + carry
digit = total % 10
carry = total // 10
```

**Complexity:** O(n) time, O(1) auxiliary space excluding the new output when all digits are nine. **Key insight:** Translate rules into precise state updates.

**Practice:** 66. Plus One; 67. Add Binary; 415. Add Strings; 43. Multiply Strings; 13. Roman to Integer.

## 5. Problem-solving decision tree

Use the problem structure before thinking about implementation. Several patterns may apply; check their assumptions.

![Figure 34](images/Arrays_and_Strings_in_Python/figure-34.png)

**Figure 34.** Pattern-selection heuristic. Specific sum problems are tested before general contiguous-segment problems to avoid prematurely choosing sliding window.

### Important distinctions

|**Problem A**|**Problem B**|**Patterns**|
|---|---|---|
|Two Sum, sorted|Two Sum, unsorted|Two pointers vs. hashing|
|Maximum sum of k|Maximum sum any length|Window vs. Kadane|
|Longest valid substring|Longest common subsequence|Window vs. DP|
|Range sums|Product except self|Prefix vs. prefix/suffix|
|Check palindrome|Longest palindromic substring|Two pointers vs. center expansion|
|Any duplicate|Missing from 1 to n|Hashing vs. cyclic placement|
|Most frequent|Guaranteed majority|Frequency vs. voting|
|Find sorted value|Find text pattern|Binary search vs. KMP|

## 6. Brute force to optimal thinking

First identify what the brute-force solution repeatedly computes.

|**Brute-force behavior**|**Optimization**|
|---|---|
|Repeatedly search for a value|Hash set|
|Check every pair|Hashing or sorted two pointers|
|Recompute overlapping window sums|Sliding window|
|Recompute arbitrary range sums|Prefix sum|
|Enumerate every subarray sum|Kadane or prefix sum + hashing|
|Recalculate products on both sides|Prefix/suffix|
|New array to remove values|Read/write pointers|
|General sort of restricted values|Index mapping / partitioning|
|Restart matching after each mismatch|KMP|

### Example: Two Sum

```python
# Brute force: O(n^2)
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
```

```python
# Optimized: O(n) expected time
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

## 6. Optimization: operation counts

Identify repeated work, store useful information and eliminate unnecessary computations. The chart below compares theoretical operation counts at four input sizes.

![Figure 35](images/Arrays_and_Strings_in_Python/figure-35.png)

**Figure 35.** Theoretical operation counts for pair checks, sorting-scale work, and hashing-scale work. Bars use a common logarithmic scale; they are not measured runtimes.

|**Input n**|**Pair checks**|**n log₂ n (rounded)**|**Hashing n**|
|---|---|---|---|
|100|4,950|664|100|
|1,000|499,500|9,966|1,000|
|10,000|49,995,000|132,877|10,000|
|100,000|4,999,950,000|1,660,964|100,000|

## 7. Python-specific mistakes to avoid

### 1. Confusing assignment with copying

```python
a = [1, 2, 3]
b = a
b[0] = 99
print(a)  # [99, 2, 3]
# Correct: shallow copies
b = a.copy()
b = a[:]
```

### 2. Creating a matrix with shared rows

```python
# Incorrect
matrix = [[0] * 3] * 3
matrix[0][0] = 1
# Correct
matrix = [[0] * 3 for _ in range(3)]
```

![Figure 36](images/Arrays_and_Strings_in_Python/figure-36.png)

**Figure 36.** List multiplication shares the same row object; a comprehension creates independent rows.

### 3. List membership inside a loop

```python
# May be O(n^2) for two lists of length n
for num in nums:
    if num in another_list:
        pass
# Expected O(n) with a set
lookup = set(another_list)
for num in nums:
    if num in lookup:
        pass
```

Use a set when order and duplicate counts are not required.

## 7. Python pitfalls (continued)

### 4. Hidden slicing costs

```python
for i in range(len(nums)):
    subarray = nums[:i]
```

Every slice copies elements: total O(n²) time despite one explicit loop.

### 5. Misunderstanding sorting

```python
nums.sort()             # Modifies original list
new_nums = sorted(nums) # Creates new list
nums = nums.sort()      # Incorrect: nums becomes None
```

### 6. Removing items while iterating

```python
# Incorrect: skips elements and causes shifting
for num in nums:
    if num == 0:
        nums.remove(num)
# Correct if extra space is allowed
nums = [num for num in nums if num != 0]
```

Use read/write pointers when the operation must be in-place.

### 7. Off-by-one errors

|**Expression**|**Meaning**|
|---|---|
|range(n)|Indices 0 through n−1|
|nums[left:right]|Excludes right|
|right - left + 1|Inclusive window length|
|right - left|Half-open range length|
|range(n-1, -1, -1)|Reverse traversal|
|prefix[right+1] - prefix[left]|Inclusive range sum|

### 8. Forgetting edge cases

Test empty input when permitted, one element, all identical elements, already sorted and reverse sorted inputs, negative numbers, zeros, repeated characters and cases with no valid answer.

## 8. Complete complexity cheat sheet

|**Pattern**|**Time**|**Auxiliary space**|
|---|---|---|
|Linear traversal|O(n)|O(1)|
|Frequency counting|O(n)*|O(u)|
|Read/write pointers|O(n)|O(1)|
|In-place reversal|O(n)|O(1)|
|Three-reversal rotation|O(n)|O(1)|
|Dutch national flag|O(n)|O(1)|
|Cyclic placement|O(n)|O(1)|
|Fixed sliding window|O(n)|O(1)|
|Variable sliding window|O(n)*|O(u)|
|Prefix sum construction|O(n)|O(n)|
|Prefix sum range query|O(1)|O(1)|
|Prefix sum + hashing|O(n)*|O(n)|
|Prefix/suffix products|O(n)|O(1)|
|Kadane|O(n)|O(1)|
|Running minimum|O(n)|O(1)|
|Boyer–Moore|O(n)|O(1)|
|Sorting + merging|O(n log n)|O(n)|
|Binary search|O(log n)|O(1)|
|Matrix traversal|O(mn)|O(1)|
|String construction|O(n)|O(n)|
|Anagram counting|O(n)*|O(u)|
|Palindrome validation|O(n)|O(1)|
|Expand around center|O(n²)|O(1)|
|Run-length compression|O(n)|O(log n)|
|String mapping|O(n)*|O(u)|
|KMP|O(n + m)|O(m)|
|Subsequence matching|O(n)|O(1)|
|Carry propagation|O(n)|O(1)|

u = distinct values or characters. * = expected hash-operation complexity. Space excludes required output and assumes optimized implementations (for example, fixed windows without an initial slice).

## 9. LeetCode practice roadmap

50 problems, ordered by learning progression. Check off a problem only when you can independently explain the pattern, write the code, justify correctness and analyze complexity. Completed: ____ / 50.

![Figure 37](images/Arrays_and_Strings_in_Python/figure-37.png)

**Figure 37.** Printable progress bar for the 50-problem roadmap.

**Level 1 — Array & string foundations**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|217|Contains Duplicate|Easy|
|[ ]|1|Two Sum|Easy|
|[ ]|485|Max Consecutive Ones|Easy|
|[ ]|121|Best Time to Buy and Sell Stock|Easy|
|[ ]|169|Majority Element|Easy|
|[ ]|66|Plus One|Easy|
|[ ]|242|Valid Anagram|Easy|
|[ ]|344|Reverse String|Easy|
|[ ]|125|Valid Palindrome|Easy|
|[ ]|392|Is Subsequence|Easy|

Level progress: ____ / 10.

### Level 2 — In-place manipulation

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|26|Remove Duplicates from Sorted Array|Easy|
|[ ]|27|Remove Element|Easy|
|[ ]|283|Move Zeroes|Easy|
|[ ]|88|Merge Sorted Array|Easy|
|[ ]|189|Rotate Array|Medium|
|[ ]|75|Sort Colors|Medium|
|[ ]|80|Remove Duplicates from Sorted Array II|Medium|
|[ ]|268|Missing Number|Easy|
|[ ]|448|Find All Numbers Disappeared in an Array|Easy|
|[ ]|442|Find All Duplicates in an Array|Medium|

Level progress: ____ / 10.

## 9. Practice roadmap (continued)

**Level 3 — Subarrays & optimization**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|643|Maximum Average Subarray I|Easy|
|[ ]|3|Longest Substring Without Repeating Characters|Medium|
|[ ]|209|Minimum Size Subarray Sum|Medium|
|[ ]|303|Range Sum Query - Immutable|Easy|
|[ ]|724|Find Pivot Index|Easy|
|[ ]|560|Subarray Sum Equals K|Medium|
|[ ]|238|Product of Array Except Self|Medium|
|[ ]|53|Maximum Subarray|Medium|
|[ ]|152|Maximum Product Subarray|Medium|
|[ ]|918|Maximum Sum Circular Subarray|Medium|

Level progress: ____ / 10.

**Level 4 — Searching, sorting & matrices**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|167|Two Sum II|Medium|
|[ ]|15|3Sum|Medium|
|[ ]|11|Container With Most Water|Medium|
|[ ]|56|Merge Intervals|Medium|
|[ ]|704|Binary Search|Easy|
|[ ]|33|Search in Rotated Sorted Array|Medium|
|[ ]|48|Rotate Image|Medium|
|[ ]|54|Spiral Matrix|Medium|
|[ ]|73|Set Matrix Zeroes|Medium|
|[ ]|41|First Missing Positive|Hard|

Level progress: ____ / 10.

## 9. Practice roadmap (continued)

**Level 5 — Advanced string patterns**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|151|Reverse Words in a String|Medium|
|[ ]|49|Group Anagrams|Medium|
|[ ]|438|Find All Anagrams in a String|Medium|
|[ ]|567|Permutation in String|Medium|
|[ ]|5|Longest Palindromic Substring|Medium|
|[ ]|647|Palindromic Substrings|Medium|
|[ ]|443|String Compression|Medium|
|[ ]|205|Isomorphic Strings|Easy|
|[ ]|28|Find the Index of the First Occurrence in a String|Easy|
|[ ]|76|Minimum Window Substring|Hard|

Level progress: ____ / 10.

## 10. Seven-day study plan

Intensive plan totaling 50 problems. If you are learning these patterns for the first time, spread it over two or three weeks.

|**Day**|**Focus**|**Topics**|**Problems**|
|---|---|---|---|
|1|Foundations|Traversal, Python operations, hashing, frequency counting|6|
|2|In-place operations|Read/write pointers, reversal, rotation, partitioning|7|
|3|Contiguous segments|Fixed and variable windows, prefix sum|7|
|4|Optimization|Kadane, prefix/suffix, running minimum, majority, cyclic<br>placement|7|
|5|Searching & matrices|Sorting, intervals, binary search, matrix traversal|7|
|6|String patterns|Anagrams, palindromes, subsequences, compression, KMP|8|
|7|Mixed revision|Solve without pattern labels; revisit mistakes|8|

## 11. Pattern recognition quiz

Select the correct technique without writing code. Score: ____ / 10. Answers appear on the following page.

**1. Find the longest substring containing no repeated characters.**

[A] Prefix sum     [B] Sliding window     [C] Binary search     [D] Cyclic placement

Answer: ______

**2. Find a missing number among distinct numbers from 0 to n with one missing.**

[A] KMP     [B] Sliding window     [C] Index mapping or XOR     [D] Center expansion

Answer: ______

**3. Count all subarrays whose sum equals k with negative numbers allowed.**

[A] Prefix sum + hashing     [B] Fixed sliding window     [C] Sorting     [D] Boyer–Moore

Answer: ______

### 4. Move all zeros to the end without changing nonzero order.

[A] Binary search     [B] Kadane     [C] Sorting     [D] Read/write pointers

Answer: ______

**5. Find the largest sum of any nonempty contiguous subarray.**

[A] KMP     [B] Kadane     [C] Cyclic placement     [D] Frequency counting

Answer: ______

## 11. Pattern recognition quiz (continued)

### 6. Find the longest palindromic substring.

[A] Center expansion     [B] Frequency counting     [C] Binary search     [D] Boyer–Moore

Answer: ______

**7. Find a guaranteed element occurring more than n/2 times in constant extra space.**

- [A] Prefix sum     [B] KMP     [C] Boyer–Moore     [D] Sliding window

Answer: ______

### 8. Compute product of all elements except self, without division.

[A] Binary search     [B] Prefix and suffix     [C] Dutch national flag     [D] Hashing

Answer: ______

### 9. Sort an array of 0, 1 and 2 in one pass with constant extra space.

[A] KMP     [B] Kadane     [C] Merge intervals     [D] Dutch national flag

Answer: ______

**10. Find a pattern in text without repeatedly comparing already matched characters.**

- [A] KMP     [B] Kadane     [C] Prefix sum     [D] Boyer–Moore voting

Answer: ______

## 11. Quiz answer key

|**#**|**Answer**|**Why**|
|---|---|---|
|1|B. Sliding window|Maintain a valid window; shrink when a repeated character enters.|
|2|C. Index mapping or XOR|The restricted numeric range allows index placement or XOR<br>cancellation.|
|3|A. Prefix sum + hashing|Count previous prefix sums equal to current prefix sum minus k.|
|4|D. Read/write pointers|Compact valid elements and fill the remaining positions with zeros.|
|5|B. Kadane|Extend the previous subarray or start a new one.|
|6|A. Center expansion|Every palindrome expands around a character or a gap.|
|7|C. Boyer–Moore|Cancel votes between different elements; the majority survives.|
|8|B. Prefix and suffix|Multiply products to the left and right.|
|9|D. Dutch national flag|Maintain four regions using low, mid and high.|
|10|A. KMP|Use LPS to preserve matched characters after a mismatch.|

Use the explanations to revisit any pattern you missed, then attempt a new problem without looking at its label.

## 12. One-line mental models

|**Pattern**|**Mental model**|
|---|---|
|Traversal|Maintain only the information you need.|
|Hashing|Remember previously encountered values.|
|Read/write pointers|Read everything, write only valid elements.|
|Two pointers|Use boundaries to eliminate unnecessary searches.|
|Rotation|Reverse sections or remap indices.|
|Partitioning|Maintain regions with known properties.|
|Cyclic placement|A value tells you its correct index.|
|Sliding window|Reuse work across overlapping segments.|
|Prefix sum|A range sum is the difference between two prefixes.|
|Prefix/suffix|Combine information from both directions.|
|Kadane|Extend the previous solution or start fresh.|
|Running minimum|Remember the best compatible starting point.|
|Boyer–Moore|Cancel different elements.|
|Sorting|Introduce order to simplify relationships.|
|Binary search|Eliminate half the search space.|
|Matrix traversal|Track rows, columns and boundaries.|
|String construction|Accumulate characters and join once.|
|Anagram|Compare frequency, not order.|
|Palindrome|Exploit symmetry.|
|Compression|Process consecutive groups together.|
|String mapping|Maintain consistent one-to-one relationships.|
|KMP|Reuse the already matched prefix.|
|Subsequence|Match in order while allowing gaps.|
|Simulation|Translate the problem rules into state updates.|

## 13. Approach any array or string problem

![Figure 38](images/Arrays_and_Strings_in_Python/figure-38.png)

**Figure 38.** Reusable eight-step workflow for approaching unfamiliar problems.

### 14. What to prioritize

|**Priority**|**Patterns**|
|---|---|
|1 — Must master|Linear traversal; hashing; two pointers; read/write; sliding window; prefix sum; basic<br>string manipulation.|
|2 — Intermediate|Kadane; prefix/suffix; sorting and merging; binary search; anagrams and palindromes;<br>matrix manipulation.|
|3 — Advanced|Cyclic placement; Dutch national flag; Boyer–Moore; center expansion; KMP; complex<br>simulation.|

**Takeaway:** Arrays and strings are foundational structures, not a single algorithmic technique. Once you recognize these 24 patterns, unfamiliar problems become variations or combinations of reusable techniques.
