# Prefix Sum Complete pattern-based guide in Python

**Data structures & algorithms | 13 core patterns + 1 bonus pattern**

Prefix Sum is a fundamental technique for range queries, contiguous subarrays, cumulative sums, frequency counting and matrices. Combined with hashing, binary search or a monotonic deque, it can turn many quadratic solutions into linear or near-linear solutions. This guide develops recognition, intuition, reusable Python templates, complexity analysis and practice problems.

**Reading map:** Sections 1–4 introduce the core idea; 5–18 cover patterns; 19–23 compare techniques and explain mistakes; 24–28 provide revision templates, a practice roadmap, a study plan and a knowledge check.

## 1. What is Prefix Sum?

A prefix sum is the cumulative sum of elements from the beginning of an array up to a position. Use a leading zero so that `prefix[i]` stores the sum of the first `i` elements, excluding `nums[i]` .

```python
nums = [2, 4, 1, 5, 3]
prefix = [0, 2, 6, 7, 12, 15]
```

![Figure 1](images/Prefix_Sum_Python_Guide/figure-01.png)

**Figure 01.** Each input element extends the preceding prefix; the leading zero makes the prefix array one element longer.

**Formula:** P[i] = sum of nums[0:i]. Equivalently, P[0] = 0 and P[i+1] = P[i] + nums[i].

|**Index**|**Element**|**Cumulative sum**||
|---|---|---|---|
|0||2|2|
|1||4|6|
|2||1|7|
|3||5|12|
|4||3|15|

### Why add an initial zero?

It eliminates special handling for ranges that start at index 0.

```python
def build_prefix(nums):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    return prefix
```

Alternatively:

```python
from itertools import accumulate
prefix = list(accumulate(nums, initial=0))
```

**Complexity:** O(n) time and O(n) auxiliary space.

## 2. Core intuition — why Prefix Sum works

Suppose you want the sum between indices L and R, inclusive. The brute-force solution loops over the range for each query:

```python
total = 0
for i in range(L, R + 1):
    total += nums[i]
```

Each query costs up to O(n). Prefix Sum precomputes once and subtracts the unwanted portion.

**Range formula:** sum(L, R) = P[R+1] − P[L].

For `nums = [2, 4, 1, 5, 3]` , L = 1 and R = 3:

![Figure 2](images/Prefix_Sum_Python_Guide/figure-02.png)

**Figure 02.** Subtract the prefix before L from the prefix ending just after R to isolate the selected range.

|**Operation**|**Brute force**|**Prefix Sum**|
|---|---|---|
|Preprocessing|O(1)|O(n)|
|Single range query|O(n)|O(1)|

|**Operation**|**Brute force**|**Prefix Sum**|
|---|---|---|
|q range queries|O(n × q)|O(n + q)|
|Extra space|O(1)|O(n)|

### Range selection demonstration

A fixed example (L = 1, R = 4) is shown below, with additional selections in the table.

![Figure 3](images/Prefix_Sum_Python_Guide/figure-03.png)

**Figure 03.** Static range-selector example: the highlighted prefix values are the only two values required.

|**L**|**R**|**Selected subarray**|**Calculation**|
|---|---|---|---|
|1|4|[4, 1, 5, 3]|15 − 2 = 13|
|0|2|[2, 4, 1]|7 − 0 = 7|
|5|6|[7, 2]|24 − 15 = 9|

## 3. When should you use Prefix Sum?

Look for contiguous subarrays and aggregate properties that can be represented as a difference between cumulative values.

|**Problem clue**|**Possible pattern**|
|---|---|
|Sum between two indices / multiple range queries|Basic Prefix Sum|
|Count subarrays with sum K|Prefix Sum + HashMap|
|Longest subarray with sum K|Prefix Sum + earliest index|
|Equal number of zeros and ones|Transformed Prefix Sum|
|Subarray sum divisible by K|Prefix Sum + Modulo|
|Left sum equals right sum|Prefix and Suffix Sum|
|Vowels or characters in a range|Prefix Frequency|

|**Problem clue**|**Possible pattern**|
|---|---|
|Sum of a rectangular matrix region|2D Prefix Sum|
|Multiple range increments|Difference Array|
|Shortest subarray with sum at least K|Prefix Sum + Monotonic Deque|
|Count sums within a range|Prefix Sum + Merge Sort|

## 4. Prefix Sum pattern roadmap

|**Pattern**|**Technique**|**Typical time**|
|---|---|---|
|1|Basic range sum|O(n) build, O(1) query|
|2|Count subarrays with target sum|O(n)|
|3|Longest subarray with target sum|O(n)|
|4|Equal frequency / balanced subarrays|O(n)|
|5|Prefix Sum + Modulo|O(n)|
|6|Prefix and Suffix Sum|O(n)|
|7|Prefix Frequency|O(n) build (fixed alphabet)|
|8|2D Prefix Sum|O(m × n) build|
|9|Difference Array|O(n + q)|
|10|Prefix XOR|O(n)|
|11|Prefix Sum + Binary Search|O(n log n)|
|12|Prefix Sum + Monotonic Deque|O(n)|
|13|Prefix Sum + Merge Sort|O(n log n)|

## 5. Pattern 1 — Basic range sum queries

**Beginner. Recognition:** Multiple queries ask for a sum between two indices, typically without changing the array.

### Example: Range Sum Query – Immutable

```python
nums   = [-2, 0, 3, -5, 2, -1]
prefix = [0, -2, -2, 1, -4, -2, -3]
# sumRange(0, 2) = 1
# sumRange(2, 5) = -1
# sumRange(0, 5) = -3
```

Precompute P, then answer each query with P[R+1] − P[L].

```python
class NumArray:
    def __init__(self, nums):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)
    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]
```

**Complexity:** O(n) preprocessing, O(1) per query, O(n) space.

**Practice:** LC 1480 Running Sum of 1d Array (Easy); 303 Range Sum Query – Immutable (Easy); 1732 Find the Highest Altitude (Easy); 1310 XOR Queries of a Subarray (Medium).

## 6. Pattern 2 — Count subarrays with sum K

**Intermediate · Essential. Recognition:** Count contiguous subarrays whose sum equals k, including arrays with negative values or zeros.

### Example and brute force

`nums = [1, 2, 3]` , `k = 3` → 2: `[1, 2]` and `[3]` .

```python
def subarray_sum(nums, k):
    count = 0
    for left in range(len(nums)):
        total = 0
        for right in range(left, len(nums)):
            total += nums[right]
            if total == k:
                count += 1
    return count
```

Time O(n²), extra space O(1).

### Optimized: Prefix Sum + HashMap

P[R+1] − P[L] = k, so **previous = current − k** . Store the frequency of each previous prefix rather than scanning them repeatedly.

![Figure 4](images/Prefix_Sum_Python_Guide/figure-04.png)

**Figure 04.** Matching a prior prefix equal to current − k identifies a valid subarray ending at the current position.

```python
def subarray_sum(nums, k):
    freq = {0: 1}
    prefix = 0
    count = 0
    for num in nums:
        prefix += num
        # Count valid previous prefixes
        count += freq.get(prefix - k, 0)
        # Record the current prefix
        freq[prefix] = freq.get(prefix, 0) + 1
    return count
```

|**Num**||**Prefix**||**Prefix − K**|**Matches**|**Count**||
|---|---|---|---|---|---|---|---|
||1||1||-2|0|0|
||2||3||0|1|1|
||3||6||3|1|2|

`freq = {0: 1}` represents the empty prefix; otherwise `[3]` for k = 3 would be missed. Look up before inserting to avoid counting empty subarrays when k = 0. Store frequencies, not a set: for `[0, 0, 0]` and k = 0, six nonempty subarrays are valid.

**Complexity:** O(n) average time, O(n) space.

**Practice:** LC 560 Subarray Sum Equals K (Medium); 930 Binary Subarrays With Sum (Medium); 1248 Count Number of Nice Subarrays (Medium); 1074 Number of Submatrices That Sum to Target (Hard).

## 7. Pattern 3 — Longest subarray with sum K

**Intermediate. Recognition:** Maximize the length of a contiguous subarray with exact sum k.

Example: `nums = [1, -1, 5, -2, 3]` , `k = 3` → 4 ( `[1, -1, 5, -2]` ). The equation is still previous = current − k. To maximize `i - previous_index` , preserve the earliest occurrence of each prefix.

```python
def longest_subarray(nums, k):
    first_seen = {0: -1}
    prefix = 0
    max_length = 0
    for i, num in enumerate(nums):
        prefix += num
        if prefix - k in first_seen:
            length = i - first_seen[prefix - k]
            max_length = max(max_length, length)
        if prefix not in first_seen:
            first_seen[prefix] = i
    return max_length
```

|**Index**||**Num**||**Prefix**|**Prefix − K**|**Valid length**|**Maximum**|
|---|---|---|---|---|---|---|---|
||0||1||1<br>-2||—<br>0|
||1||-1||0<br>-3||—<br>0|

|**Index**||**Num**|**Prefix**|**Prefix − K**|**Valid length**|**Maximum**|
|---|---|---|---|---|---|---|
||2||5|5<br>2||—<br>0|
||3||-2|3<br>0||4<br>4|
||4||3|6<br>3||1<br>4|

The empty prefix has conceptual last-element index -1. When prefix 0 reappears at index 1, retain -1 so ranges beginning at 0 remain available.

### Variation: Shortest subarray with sum exactly K

Store the latest occurrence instead, to minimize distance.

```python
def shortest_subarray_exact(nums, k):
    last_seen = {0: -1}
    prefix = 0
    min_length = float('inf')
    for i, num in enumerate(nums):
        prefix += num
        if prefix - k in last_seen:
            length = i - last_seen[prefix - k]
            min_length = min(min_length, length)
        last_seen[prefix] = i
    return min_length if min_length != float('inf') else -1
```

|**Objective**|**What to store**|
|---|---|
|Existence|Set of prefix sums|
|Count|Frequency|
|Longest|Earliest index|
|Shortest exact sum|Latest index|

**Complexity:** O(n) average time, O(n) space.

**Practice:** LC 325 Maximum Size Subarray Sum Equals k (Medium); 525 Contiguous Array (Medium); 1124 Longest Well-Performing Interval (Medium).

## 8. Pattern 4 — Transformed Prefix Sum / balanced subarrays

**Intermediate. Recognition:** Equal frequencies, balanced elements, or exactly k elements satisfying a condition.

### Example: Contiguous Array

`nums = [0, 1, 0, 1, 1, 0]` → 6. Map zero to -1 and one to +1. Equal counts then correspond to zero sum, reducing the problem to Pattern 3.

![Figure 5](images/Prefix_Sum_Python_Guide/figure-05.png)

**Figure 05.** The binary balance transformation reduces an equal-count problem to an exact zero-sum problem.

```python
def find_max_length(nums):
    first_seen = {0: -1}
    balance = 0
    max_length = 0
    for i, num in enumerate(nums):
        balance += 1 if num == 1 else -1
        if balance in first_seen:
            max_length = max(max_length, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return max_length
```

|**Original requirement**|**Transformation**|**Target**|
|---|---|---|
|Equal zeros and ones|0 → -1, 1 → +1|Sum = 0|
|Equal A and B|A → +1, B → -1, others → 0|Sum = 0|
|Exactly K odd numbers|Odd → 1, even → 0|Sum = K|
|Exactly K negative numbers|Negative → 1, others → 0|Sum = K|
|Equal positive and negative counts|Positive → 1, negative → -1, zero → 0|Sum = 0|
|Average equals K|Each x → x − K|Sum = 0|

### Count subarrays containing exactly K odd numbers

```python
def number_of_subarrays(nums, k):
    freq = {0: 1}
    prefix = 0
    count = 0
    for num in nums:
        prefix += num % 2
        count += freq.get(prefix - k, 0)
        freq[prefix] = freq.get(prefix, 0) + 1
    return count
```

**Complexity:** O(n) average time, O(n) space.

**Practice:** LC 525 Contiguous Array; 1248 Count Number of Nice Subarrays; 930 Binary Subarrays With Sum; 1124 Longest Well-Performing Interval (all Medium).

## 9. Pattern 5 — Prefix Sum + Modulo

**Intermediate. Recognition:** Count or find subarrays whose sum is divisible by k or has a specified remainder.

Example: `nums = [4, 5, 0, -2, -3, 1]` , `k = 5` → 7.

(P[R+1] − P[L]) mod k = 0 exactly when **P[R+1] mod k = P[L] mod k** . For example, 7 and 17 both leave remainder 2 modulo 5; their difference 10 is divisible by 5.

```python
def subarrays_div_by_k(nums, k):
    freq = {0: 1}
    prefix = 0
    count = 0
    for num in nums:
        prefix += num
        remainder = prefix % k
        count += freq.get(remainder, 0)
        freq[remainder] = freq.get(remainder, 0) + 1
    return count
```

|**Num**||**Prefix**||**Remainder**|**New matches**||**Count**|
|---|---|---|---|---|---|---|---|
||4||4||4|0|0|
||5||9||4|1|1|
||0||9||4|2|3|
||-2||7||2|0|3|
||-3||4||4|3|6|
||1||5||0|1|7|

Python produces a nonnegative remainder for a positive divisor. Both templates assume k > 0.

### Variation: Continuous Subarray Sum

Check whether a divisible subarray of length at least two exists.

```python
def check_subarray_sum(nums, k):
    first_seen = {0: -1}
    prefix = 0
    for i, num in enumerate(nums):
        prefix += num
        remainder = prefix % k
        if remainder in first_seen:
            if i - first_seen[remainder] >= 2:
                return True
        else:
            first_seen[remainder] = i
    return False
```

If k = 0 is permitted, avoid modulo by zero and check for an exact zero-sum subarray of length at least two (use `prefix` as the key).

**Complexity:** O(n) average time, O(min(n, k)) space for positive k (plus constant initial storage).

**Practice:** LC 974 Subarray Sums Divisible by K; 523 Continuous Subarray Sum; 1590 Make Sum Divisible by P; 2845 Count of Interesting Subarrays (all Medium).

## 10. Pattern 6 — Prefix and suffix sum

**Beginner. Recognition:** Left/right sums, equilibrium positions, splitting arrays or directional contributions.

```python
nums   = [2, 4, 1, 5, 3]
prefix = [0, 2, 6, 7, 12, 15]
suffix = [15, 13, 9, 8, 3, 0]
def build_prefix_suffix(nums):
    n = len(nums)
    prefix = [0] * (n + 1)
    suffix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + nums[i]
    return prefix, suffix
```

At index i, `left_sum = prefix[i]` , `right_sum = suffix[i+1]` .

### Example: Find Pivot Index

Find the index where left and right sums are equal.

![Figure 6](images/Prefix_Sum_Python_Guide/figure-06.png)

**Figure 06.** The pivot itself is excluded; both sides of index 3 sum to 11.

You do not need both arrays: rightSum = totalSum − leftSum − nums[i].

```python
def pivot_index(nums):
    total = sum(nums)
    left_sum = 0
    for i, num in enumerate(nums):
        right_sum = total - left_sum - num
        if left_sum == right_sum:
            return i
        left_sum += num
    return -1
```

**Complexity:** O(n) time, O(1) extra space for the optimized pivot algorithm.

**Practice:** LC 724 Find Pivot Index (Easy); 1991 Find the Middle Index in Array (Easy); 2270 Number of Ways to Split Array (Medium); 238 Product of Array Except Self (Medium); 1653 Minimum Deletions to Make String Balanced (Medium). LC 238 uses directional products rather than sums.

## 11. Pattern 7 — Prefix frequency / prefix count

**Intermediate. Recognition:** Count occurrences of a character, element or condition within a range.

### Example: Count vowels in a given range

For `s = "abecidof"` , map vowels to 1 and other characters to 0.

|**Character**|**a**|**b**|**e**|**c**|**i**|**d**|**o**|**f**|
|---|---|---|---|---|---|---|---|---|
|Is vowel|1|0|1|0|1|0|1|0|
|Running count|1|1|2|2|3|3|4|4|

```python
def build_vowel_prefix(s):
    vowels = set('aeiou')
    prefix = [0]
    for char in s:
        prefix.append(prefix[-1] + int(char in vowels))
    return prefix
def count_vowels(prefix, left, right):
    return prefix[right + 1] - prefix[left]
prefix = build_vowel_prefix('abecidof')
print(count_vowels(prefix, 1, 6))  # 3
```

### Track all 26 character frequencies

Assumes lowercase English letters.

```python
def build_char_prefix(s):
    n = len(s)
    prefix = [[0] * 26 for _ in range(n + 1)]
    for i, char in enumerate(s):
        prefix[i + 1] = prefix[i].copy()
        prefix[i + 1][ord(char) - ord('a')] += 1
    return prefix
def char_frequency(prefix, left, right, char):
    c = ord(char) - ord('a')
    return prefix[right + 1][c] - prefix[left][c]
```

|**Operation**|**Complexity (alphabet size σ)**|
|---|---|
|Preprocessing|O(n × σ)|
|Single character query|O(1)|
|All character frequencies|O(σ)|

|**Operation**|**Complexity (alphabet size σ)**|
|---|---|
|Space|O(n × σ)|

For a fixed alphabet of 26 letters, build time and space are O(n).

**Practice:** LC 2559 Count Vowel Strings in Ranges; 1177 Can Make Palindrome from Substring; 1906 Minimum Absolute Difference Queries; 2055 Plates Between Candles (all Medium).

## 12. Pattern 8 — 2D Prefix Sum

**Intermediate · Essential. Recognition:** Rectangular matrix regions, submatrices, grid queries or counts of objects inside boundaries.

Example: `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` . Find the sum from (1, 1) to (2, 2), inclusive: 5 + 6 + 8 + 9 = 28.

![Figure 7](images/Prefix_Sum_Python_Guide/figure-07.png)

**Figure 07.** The selected original matrix rectangle (left) and the four required padded-prefix entries (right).

### Step 1: Construct the prefix matrix

For an m × n matrix, allocate (m+1) × (n+1) with a zero row and column.

#### P[i+1][j+1] = A[i][j] + P[i][j+1] + P[i+1][j] − P[i][j]

The above and left cumulative regions overlap. Subtract the top-left region once to avoid double counting.

### Step 2: Calculate a rectangle sum

For inclusive corners (r1, c1) and (r2, c2):

**sum = P[r2+1][c2+1] − P[r1][c2+1] − P[r2+1][c1] + P[r1][c1]**

![Figure 8](images/Prefix_Sum_Python_Guide/figure-08.png)

**Figure 08.** Inclusion-exclusion: subtract the top and left regions, then add back their doubly subtracted overlap.

This is the inclusion-exclusion principle.

```python
class NumMatrix:
    def __init__(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        self.prefix = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                self.prefix[i + 1][j + 1] = (
                    matrix[i][j]
                    + self.prefix[i][j + 1]
                    + self.prefix[i + 1][j]
                    - self.prefix[i][j]
                )
    def sumRegion(self, r1, c1, r2, c2):
        p = self.prefix
        return (
            p[r2 + 1][c2 + 1]
            - p[r1][c2 + 1]
            - p[r2 + 1][c1]
            + p[r1][c1]
        )
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
obj = NumMatrix(matrix)
print(obj.sumRegion(1, 1, 2, 2))  # 28
```

Assumes a nonempty rectangular matrix. **Complexity:** O(m × n) build and space, O(1) rectangle query.

**Practice:** LC 304 Range Sum Query 2D – Immutable (Medium); 1314 Matrix Block Sum (Medium); 1292 Maximum Side Length of a Square with Sum Less than or Equal to Threshold (Medium); 1074 Number of Submatrices That Sum to Target (Hard); 221 Maximal Square (Medium, alternative prefix approach).

## 13. Pattern 9 — Difference Array

**Intermediate · Essential. Recognition:** Multiple operations increase or decrease all elements within ranges; only final values are needed.

```python
nums = [0, 0, 0, 0, 0]
updates = [
    [1, 3, 2],   # Add 2 to indices 1 through 3
    [2, 4, 3],   # Add 3 to indices 2 through 4
    [0, 2, -2]   # Subtract 2 from indices 0 through 2
]
# Expected: [-2, 0, 3, 5, 3]
```

Brute force updates every element in every range, O(nq) worst-case time.

```python
for left, right, value in updates:
    for i in range(left, right + 1):
        nums[i] += value
```

Instead, mark the start and stop: `diff[left] += value` , `diff[right+1] -= value` . Accumulating the difference array reconstructs the updates.

![Figure 9](images/Prefix_Sum_Python_Guide/figure-09.png)

**Figure 09.** Two boundary events implement the update +2 on indices 1–3; a prefix scan spreads the change across the range.

```python
def range_addition(n, updates):
    diff = [0] * (n + 1)
    for left, right, value in updates:
        diff[left] += value
        diff[right + 1] -= value
    result = [0] * n
    running = 0
    for i in range(n):
        running += diff[i]
        result[i] = running
    return result
```

|**Operation**|**Difference array**|
|---|---|
|Initial|[0, 0, 0, 0, 0, 0]|
|Add 2 to [1,3]|[0, 2, 0, 0, -2, 0]|
|Add 3 to [2,4]|[0, 2, 3, 0, -2, -3]|
|Add -2 to [0,2]|[-2, 2, 3, 2, -2, -3]|

##### Difference array

Reconstruct first 5 [-2, 0, 3, 5, 3]

For a nonzero initial array, use `result[i] = nums[i] + running` .

|**Operation**|**Complexity**|
|---|---|
|Each range update|O(1)|
|All q updates|O(q)|
|Reconstruction|O(n)|
|Total|O(n + q)|
|Extra space|O(n)|

|**Prefix Sum**|**Difference Array**|
|---|---|
|Optimizes range queries|Optimizes range updates|
|Precomputes cumulative values|Records boundary changes|
|Query by subtraction|Reconstruct by accumulation|
|Static range data|Batched range updates|

**Practice:** LC 370 Range Addition; 1094 Car Pooling; 1109 Corporate Flight Bookings; 2381 Shifting Letters II; 2536 Increment Submatrices by One (all Medium).

## 14. Pattern 10 — Prefix XOR

**Intermediate. Recognition:** Range XOR queries, subarray XOR, or count subarrays whose XOR equals a target.

XOR cancels: a ⊕ a = 0 and a ⊕ 0 = a. This gives range XOR = P[R+1] ⊕ P[L].

```python
nums = [3, 8, 2, 6]
prefix = [0]
for num in nums:
    prefix.append(prefix[-1] ^ num)
# [0, 3, 11, 9, 15]
def range_xor(prefix, left, right):
    return prefix[right + 1] ^ prefix[left]
```

### Count subarrays with XOR equal to K

Current ⊕ previous = k, so previous = current ⊕ k. Replace the subtraction lookup with XOR.

```python
def count_subarrays_xor(nums, k):
    freq = {0: 1}
    prefix = 0
    count = 0
    for num in nums:
        prefix ^= num
        count += freq.get(prefix ^ k, 0)
        freq[prefix] = freq.get(prefix, 0) + 1
    return count
```

**Complexity:** O(n) average time, O(n) space.

**Practice:** LC 1310 XOR Queries of a Subarray (Medium); 1442 Count Triplets That Can Form Two Arrays of Equal XOR (Medium); Count Subarrays with Given XOR (standard DSA, Medium); LC 1542 Find Longest Awesome Substring (Hard, prefix bitmask).

## 15. Pattern 11 — Prefix Sum + Binary Search

**Intermediate to advanced. Recognition:** Locate a cumulative threshold or minimize/maximize a subarray length when prefix values are sorted. Commonly all elements are nonnegative.

Example: `nums = [2, 3, 1, 2, 4, 3]` , `target = 7` → 2 ( `[4, 3]` ).

For a start `left` , seek the first `end` with P[end] − P[left] ≥ target, or **P[end] ≥ P[left] + target** . The prefix array `[0, 2, 5, 6, 8, 12, 15]` is nondecreasing, enabling binary search.

```python
from bisect import bisect_left
def min_subarray_len(target, nums):
    n = len(nums)
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)
    answer = float('inf')
    for left in range(n):
        required = prefix[left] + target
        end = bisect_left(prefix, required, lo=left + 1)
        if end <= n:
            answer = min(answer, end - left)
    return answer if answer != float('inf') else 0
```

**Complexity:** O(n log n) time, O(n) space.

Negative numbers can make prefixes unsorted: `[3, -5, 4, 2]` → `[0, 3, -2, 2, 4]` , invalidating direct binary search. For the positive-only standard problem, Sliding Window is better: O(n) time, O(1) extra space.

**Practice:** LC 209 Minimum Size Subarray Sum (Medium); 2389 Longest Subsequence With Limited Sum (Easy); 1292 Maximum Side Length of a Square with Sum Less than or Equal to Threshold (Medium); 528 Random Pick with Weight (Medium).

## 16. Pattern 12 — Prefix Sum + Monotonic Deque

**Advanced. Recognition:** Shortest subarray whose sum is at least k, with negative numbers allowed. Sliding Window is unreliable because adding a negative can decrease the sum and removing one can increase it.

Example: `nums = [2, -1, 2]` , `k = 3` → 3. We need P[j] − P[i] ≥ k while minimizing j − i. Maintain a deque of candidate starting indices ordered by increasing prefix values.

**Rule 1 — Remove valid candidates from the front.** If the current prefix minus the front prefix is at least k, update the shortest answer and remove the front. A later endpoint would only give a longer subarray from that start.

**Rule 2 — Remove dominated candidates from the back.** If the current prefix is less than or equal to the back prefix, the current index is a better future start: it is later and its prefix is no larger.

```python
from collections import deque
def shortest_subarray(nums, k):
    n = len(nums)
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)
    dq = deque()
    answer = float('inf')
    for i in range(n + 1):
        # Rule 1: Find valid subarrays
        while dq and prefix[i] - prefix[dq[0]] >= k:
            answer = min(answer, i - dq.popleft())
        # Rule 2: Remove dominated starting points
        while dq and prefix[i] <= prefix[dq[-1]]:
            dq.pop()
        dq.append(i)
    return answer if answer != float('inf') else -1
```

![Figure 10](images/Prefix_Sum_Python_Guide/figure-10.png)

**Figure 10.** Four deque states, shown in order; candidate indices are listed front to back.

Every prefix index enters the deque once and is removed at most once. **Complexity:** amortized O(n) time, O(n) space.

**Practice:** LC 862 Shortest Subarray with Sum at Least K (Hard); Maximum Subarray Sum with Length Between A and B (Advanced); LC 1425 Constrained Subsequence Sum (Hard, related monotonic deque technique).

## 17. Pattern 13 — Prefix Sum + Merge Sort

**Advanced. Recognition:** Count subarrays whose sums fall in an interval, potentially with negative numbers.

Example: `nums = [-2, 5, -1]` , `lower = -2` , `upper = 2` → 3. Valid subarrays: `[-2]` , `[-1]` , `[-2, 5, -1]` .

Count prefix pairs i < j with lower ≤ P[j] − P[i] ≤ upper. Equivalently, **P[i] + lower ≤ P[j] ≤ P[i] + upper** . A HashMap cannot efficiently count arbitrary numerical ranges. Modified Merge Sort counts valid pairs across sorted halves while retaining original left-before-right index ordering.

```python
def count_range_sum(nums, lower, upper):
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)
    def merge_sort(left, right):
        if right - left <= 1:
            return 0
        mid = (left + right) // 2
        count = merge_sort(left, mid) + merge_sort(mid, right)
        low = high = mid
        # Count valid pairs across the two halves
        for i in range(left, mid):
            while low < right and prefix[low] - prefix[i] < lower:
                low += 1
            while high < right and prefix[high] - prefix[i] <= upper:
                high += 1
            count += high - low
        # Merge the sorted halves
        merged = []
        i, j = left, mid
        while i < mid and j < right:
            if prefix[i] <= prefix[j]:
                merged.append(prefix[i])
                i += 1
            else:
                merged.append(prefix[j])
                j += 1
        merged.extend(prefix[i:mid])
        merged.extend(prefix[j:right])
        prefix[left:right] = merged
        return count
    return merge_sort(0, len(prefix))
```

The low and high pointers locate the valid interval for each left-half value and only move forward because both halves are sorted. Assumes lower ≤ upper.

**Complexity:** O(n log n) time, O(n) space. Fenwick Trees, Segment Trees or balanced ordered structures can also maintain frequencies of prior prefixes and query intervals.

**Practice:** LC 327 Count of Range Sum (Hard); 315 Count of Smaller Numbers After Self (Hard); 493 Reverse Pairs (Hard, related merge-sort counting).

## 18. Bonus pattern — Maximum subarray sum using prefix minimum

**Intermediate.** Kadane's Algorithm is the usual solution, but Prefix Sum gives another useful perspective.

Example: `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` → 6 ( `[4, -1, 2, 1]` ). For a fixed endpoint j, maximize P[j] − P[i] by subtracting the smallest earlier prefix. No HashMap needed.

```python
def max_subarray(nums):
    prefix = 0
    min_prefix = 0
    answer = float('-inf')
    for num in nums:
        prefix += num
        answer = max(answer, prefix - min_prefix)
        min_prefix = min(min_prefix, prefix)
    return answer
```

Assumes a nonempty array. Update the answer before the minimum to exclude empty subarrays. **Complexity:** O(n) time, O(1) extra space.

### Kadane's Algorithm equivalent

```python
def max_subarray(nums):
    current = answer = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        answer = max(answer, current)
    return answer
```

This version creates an O(n) Python slice. Iterate using indices instead of `nums[1:]` for O(1) extra space.

**Practice:** LC 53 Maximum Subarray (Medium); 918 Maximum Sum Circular Subarray (Medium); 1749 Maximum Absolute Sum of Any Subarray (Medium); 363 Max Sum of Rectangle No Larger Than K (Hard).

## 19. How Prefix Sum combines with other DSA techniques

![Figure 11](images/Prefix_Sum_Python_Guide/figure-11.png)

**Figure 11.** Six supporting techniques and the kinds of problems they help solve.

## 20. Prefix Sum vs Sliding Window vs Two Pointers

|**Feature**|**Prefix Sum**|**Sliding Window**|**Two Pointers**|
|---|---|---|---|
|Range sum queries|Excellent|Limited|Limited|
|Contiguous subarrays|Excellent|Excellent|Sometimes|
|Negative numbers|Supported|Depends on condition|Depends on problem|
|Exact target sum|Prefix + HashMap|Suitable cases|Depends on ordering|
|Fixed-size windows|Supported|Excellent|Supported|
|Sorted pair problems|Not typical|Not typical|Excellent|
|Multiple static queries|Excellent|Not typical|Not typical|
|Typical space|O(n)|O(1) or O(k)|O(1)|

### Why Sliding Window can fail with negative numbers

For `nums = [4, -2, 1]` , k = 3, a positive-only Sliding Window might shrink when the sum first reaches 4, missing the valid full subarray `[4, -2, 1]` . Adding a subsequent element may decrease the sum. Prefix Sum + HashMap does not rely on monotonicity.

|**Problem**|**Preferred technique**|
|---|---|
|Maximum sum of a fixed-size subarray|Sliding Window|
|Count exact-sum subarrays, arbitrary integers|Prefix Sum + HashMap|
|Minimum length with sum at least K, positive integers|Sliding Window|
|Minimum length with sum at least K, arbitrary integers|Prefix Sum + Monotonic Deque|
|Two numbers with target sum in a sorted array|Two Pointers|
|Multiple range sum queries|Prefix Sum|
|Multiple range increments|Difference Array|

Do not automatically choose Sliding Window for every subarray problem. Verify that expanding and shrinking the window changes the relevant condition predictably.

## 21. Prefix Sum vs Fenwick Tree vs Segment Tree

Ordinary Prefix Sum is ideal for static data; frequent modifications can make rebuilding prefix values expensive.

|**Operation**|**Prefix Sum**|**Fenwick Tree**|**Segment Tree**|
|---|---|---|---|
|Build|O(n)|O(n)*|O(n)|
|Range sum query|O(1)|O(log n)|O(log n)|

|**Operation**|**Prefix Sum**|**Fenwick Tree**|**Segment Tree**|
|---|---|---|---|
|Point update|O(n)|O(log n)|O(log n)|
|Range update|O(n)|O(log n)*|O(log n)*|
|Extra space|O(n)|O(n)|O(n)|
|Implementation|Simple|Moderate|More complex|

_With the appropriate construction or range-update implementation, such as a two-tree Fenwick approach or lazy propagation._

Use Prefix Sum for static range queries, Difference Arrays for batched updates, and Fenwick or Segment Trees for interleaved updates and queries.

## 22. How to identify the correct Prefix Sum pattern

![Figure 12](images/Prefix_Sum_Python_Guide/figure-12.png)

**Figure 12.** Decision framework: map the problem objective to the appropriate prefix-sum pattern.

For each problem, ask:

1. Can the required property be represented as a difference between two prefix states?

   - Is the objective a count, maximum length, minimum length or existence?

2.

3. What information about previous prefixes must be stored?

4. Are negative numbers allowed?

5. Which supporting structure fits: HashMap, binary search, deque, or another structure?

Deriving these choices is more useful than memorizing individual solutions.

## 23. Common mistakes and how to avoid them

### 1. Off-by-one errors

```python
# Wrong for inclusive right boundary
prefix[right] - prefix[left]
# Correct with a leading zero
prefix[right + 1] - prefix[left]
```

### 2. Forgetting the empty prefix

```python
# Incorrect for counting: freq = {}
freq = {0: 1}           # Counting
first_seen = {0: -1}    # Index-based problems
```

### 3. Inserting before looking up

```python
# Incorrect order
freq[prefix] = freq.get(prefix, 0) + 1
count += freq.get(prefix - k, 0)
# Correct order
count += freq.get(prefix - k, 0)
freq[prefix] = freq.get(prefix, 0) + 1
```

Incorrect order can count empty subarrays for k = 0.

### 4. Overwriting the earliest index

```python
# Wrong for longest: first_seen[prefix] = i
if prefix not in first_seen:
    first_seen[prefix] = i
# Or:
first_seen.setdefault(prefix, i)
```

### 5. Using a set when frequencies are required

`seen = {0}` tracks existence only. Use a frequency dictionary to count all starting positions.

### 6. Assuming Prefix Sum is always sorted

Prefix values are nondecreasing only when all elements are nonnegative. For `[4, -6, 3]` , prefixes `[0, 4, -2, 1]` are not sorted; direct binary search is invalid.

### 7. Incorrect 2D initialization

```python
# Wrong: shared row references
prefix = [[0] * (n + 1)] * (m + 1)
# Correct: independent rows
prefix = [[0] * (n + 1) for _ in range(m + 1)]
```

### 8. Confusing subarrays with subsequences

For `[1, 2, 3, 4]` , `[2, 3]` is a contiguous subarray, while `[1, 3]` is a noncontiguous subsequence. Ordinary prefix subtraction represents contiguous ranges only.

## 24. Master Prefix Sum cheat sheet

### Essential formulas

|**Requirement**|**Formula**|
|---|---|
|Build prefix|`P[i+1] = P[i] + nums[i]`|
|Range sum|`P[R+1] - P[L]`|
|Target sum K|`previous = current - k`|
|Zero sum|`previous = current`|
|Divisible by K|`previous % k == current % k`|
|Range XOR|`P[R+1] ^ P[L]`|
|Target XOR|`previous = current ^ k`|
|Range average|`(P[R+1] - P[L]) / (R-L+1)`|
|Pivot index|`left == total - left - nums[i]`|
|Maximum subarray sum|`current - min_prefix`|
|Range increment|`diff[L] += x; diff[R+1] -= x`|

### HashMap initialization

|**Objective**|**Initialization**|**Value stored**|
|---|---|---|
|Existence|`{0}`|Prefix value (set)|
|Count subarrays|`{0: 1}`|Frequency|
|Longest subarray|`{0: -1}`|Earliest index|
|Shortest exact sum|`{0: -1}`|Latest index|
|Count divisible|`{0: 1}`|Remainder frequency|
|Longest balanced|`{0: -1}`|Earliest balance index|

### Five reusable templates

All five templates are shown below.

#### Range sum

```python
prefix = [0]
for num in nums:
    prefix.append(prefix[-1] + num)
range_sum = prefix[right + 1] - prefix[left]
```

#### Count

```python
freq = {0: 1}
prefix = count = 0
for num in nums:
    prefix += num
    count += freq.get(prefix - k, 0)
    freq[prefix] = freq.get(prefix, 0) + 1
```

#### Longest

```python
first = {0: -1}
prefix = answer = 0
for i, num in enumerate(nums):
    prefix += num
    if prefix - k in first:
        answer = max(answer, i - first[prefix - k])
    first.setdefault(prefix, i)
```

#### Modulo

```python
freq = {0: 1}
prefix = count = 0
for num in nums:
    prefix += num
    r = prefix % k
    count += freq.get(r, 0)
    freq[r] = freq.get(r, 0) + 1
```

#### Difference

```python
diff = [0] * (n + 1)
for left, right, value in updates:
    diff[left] += value
    diff[right + 1] -= value
for i in range(1, n):
    diff[i] += diff[i - 1]
result = diff[:n]
```

## 25. Recommended LeetCode practice roadmap

Solve these in order; each level builds on the previous one. Use the empty boxes to track progress on paper.

### Level 1 — Fundamentals

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||1480. Running Sum of 1d Array|Easy|
||1732. Find the Highest Altitude|Easy|
||303. Range Sum Query – Immutable|Easy|
||724. Find Pivot Index|Easy|
||1991. Find the Middle Index in Array|Easy|

### Level 2 — Prefix Sum + Hashing

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||560. Subarray Sum Equals K|Medium|
||325. Maximum Size Subarray Sum Equals k|Medium|
||525. Contiguous Array|Medium|
||930. Binary Subarrays With Sum|Medium|
||1248. Count Number of Nice Subarrays|Medium|
||1124. Longest Well‐Performing Interval|Medium|

**Level 3 — Modulo and specialized patterns**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||974. Subarray Sums Divisible by K|Medium|
||523. Continuous Subarray Sum|Medium|
||1590. Make Sum Divisible by P|Medium|
||1310. XOR Queries of a Subarray|Medium|
||2559. Count Vowel Strings in Ranges|Medium|
||1177. Can Make Palindrome from Substring|Medium|

**Level 4 — Matrices and range updates**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||304. Range Sum Query 2D – Immutable|Medium|
||1314. Matrix Block Sum|Medium|

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||370. Range Addition|Medium|
||1094. Car Pooling|Medium|
||1109. Corporate Flight Bookings|Medium|
||2381. Shifting Letters II|Medium|
||2536. Increment Submatrices by One|Medium|

### Level 5 — Advanced combinations

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||53. Maximum Subarray|Medium|
||209. Minimum Size Subarray Sum|Medium|
||1292. Maximum Side Length of a Square with Sum Less than or Equal to Threshold|Medium|
||862. Shortest Subarray with Sum at Least K|Hard|
||327. Count of Range Sum|Hard|
||1074. Number of Submatrices That Sum to Target|Hard|

Printable practice tracker — 30 problems in five progressive levels.

LC 325 and LC 370 may require Premium access.

## 26. Seven-day study plan

Assuming 1–2 hours per day:

|**Day**|**Topic**|**Problems**|
|---|---|---|
|1|Basic Prefix Sum, Prefix/Suffix|1480, 303, 724|
|2|Prefix Sum + HashMap|560, 325, 930|
|3|Transformations and balanced arrays|525, 1248|
|4|Modulo and XOR|974, 523, 1310|
|5|Prefix Frequency and 2D Prefix Sum|2559, 304, 1314|
|6|Difference Array|370, 1094, 1109, 2381|
|7|Advanced patterns and revision|53, 209, 862, 327|

Day 7 introduces the advanced problems rather than expecting complete mastery in one session. For each problem, derive a brute-force solution, identify repeated work, derive the prefix equation, write the optimized solution from memory, and test edge cases.

## 27. Test your understanding

Choose one answer for each question before checking the answer key.

#### 1. You have 100,000 range sum queries on an immutable array. Which technique is best?

|A. Sliding Window<br>B. Basic Prefix Sum|
|---|
|C. Nested loops<br>D. Monotonic Stack|
|**2. To count subarrays with sum K, what previous prefix value should you search for?**|
|A. prefix + k<br>B. k - prefix|
|C. prefix - k<br>D. prefix % k|
|**3. What should the HashMap store to find the longest subarray with sum K?**|
|A. Frequency<br>B. Latest index|
|C. Earliest index<br>D. Maximum prefix value|
|**4. How do you transform a binary array to find equal numbers of zeros and ones?**|
|A. Replace 1 with 0<br>B. Replace 0 with -1|
|C. Sort the array<br>D. Replace all values with 1|
|**5. Two prefixes have the same remainder modulo K. What does this imply?**|
|A. They are equal<br>B. Their difference is divisible by K|
|C. Their sum is always zero<br>D. Their indices differ by K|
|**6. Which technique handles multiple range increments most efficiently when only the final array is needed?**<br>i|
|A. Binary Search<br>B. Basic Prefix Sum|
|C. Difference Array<br>D. Sliding Window|
|**7. Find the shortest subarray with sum at least K when negative numbers are allowed.**<br>i|
|A. Ordinary Sliding Window<br>B. Prefix Sum + Monotonic Deque|
|C. HashMap frequencies only<br>D. Sort the array|
|**8. Why should the current prefix be inserted after checking for matches?**|
|A. To sort the HashMap<br>B. To reduce memory usage|
|C. To avoid counting empty subarrays<br>D. To avoid negative numbers|

### Answer key

|**Question**|**Correct answer and explanation**|
|---|---|
|1|**B. Basic Prefix Sum**— Build in O(n), answer each query in O(1).|
|2|**C. prefix - k**— Current prefix minus previous prefix equals k.|
|3|**C. Earliest index**— The earliest matching index maximizes distance.|
|4|**B. Replace 0 with -1**— Equal counts of +1 and -1 sum to zero.|

##### Question Correct answer and explanation

|5|**B. Their difference is divisible by K**— Their difference is an integer multiple of k.|
|---|---|
|6|**C. Difference Array**— Record two boundaries per update, then reconstruct once.|
|7|**B. Prefix Sum + Monotonic Deque**— The deque maintains useful starting prefixes without requiring positive<br>values.|
|8|**C. To avoid counting empty subarrays**— Inserting first can match the current prefix to itself when k = 0.|
|**Score: __**|**__ / 8**|

Printable knowledge check with answer key.

## 28. Final revision notes

Prioritize the following five patterns when revising for an interview.

|**Priority**||**Pattern**|**Must-know problem**|
|---|---|---|---|
||1|Prefix Sum + HashMap frequency|LC 560|
||2|Prefix Sum + earliest index|LC 525|
||3|Prefix Sum + Modulo|LC 974|
||4|Basic and 2D range queries|LC 303, 304|
||5|Difference Array|LC 1109|

Learn advanced combinations after you can solve these independently.

![Figure 13](images/Prefix_Sum_Python_Guide/figure-13.png)

**Figure 13.** For exact-target subarray problems, the objective determines which information about earlier prefix states is stored.

Remember three principles: **Precompute once, query many times. A subarray sum is the difference between two prefix sums. Choose what to store about previous prefixes based on the objective.**

Throughout this guide, use zero-based indexing, inclusive range boundaries and an initial empty prefix. Prefix Sum is not just a range-sum technique; it is a general framework for solving contiguous subarray problems.
