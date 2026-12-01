# BINARY SEARCH IN PYTHON

A complete pattern-based guide

A practical study and revision report covering search fundamentals, 15 algorithmic patterns, Python implementations, worked examples, complexity analysis, and a structured practice plan.

### 01 / Foundations

Sections 1–4 · Search mechanics, monotonicity, core templates and taxonomy

### 02 / Index and structural search

Sections 5–13 · Exact search, boundaries, rotated arrays, peaks and pairs

### 03 / Answer-space search

Sections 14–19 · Feasibility, mathematical, matrix, exponential and continuous search

### 04 / Application and revision

Sections 20–31 · bisect, combinations, decisions, mistakes, practice and mastery

Reading approach: understand the elimination invariant, trace the example, implement the template independently, and then solve related problems.

## 1. Binary search fundamentals

### 1.1 What is binary search?

Binary search repeatedly divides an ordered search space into two parts and eliminates the part that cannot contain the answer. It is not limited to finding an element in a sorted array; it can find boundaries, optimize answers and exploit structural properties. The key is proving which part can safely be eliminated.

```python
nums = [2, 5, 8, 12, 16, 23, 38, 56, 72]
target = 23
```

![Figure 1](images/Binary_Search_in_Python/figure-01.png)

**Figure 1.** Three midpoint comparisons locate target 23. Blue marks the midpoint or remaining search space; green marks the match.

### 1.2 Linear search vs. binary search

|**Property**|**Linear search**|**Binary search**|
|---|---|---|
|Approach|Sequential|Divide search space|
|Sorted data required|No|Not always; safe elimination rule required|
|Best time|O(1)|O(1)|
|Worst time|O(n)|O(log n)|
|Iterative space|O(1)|O(1)|

![Figure 2](images/Binary_Search_in_Python/figure-02.png)

**Figure 2.** Worst-case midpoint checks versus linear comparisons. Bar lengths use a logarithmic scale; one million elements need at most 20 binary search checks.

### 1.3 Why O(log n)?

![Figure 3](images/Binary_Search_in_Python/figure-03.png)

**Figure 3.** Each step roughly halves the remaining search space: 64 → 32 → 16 → 8 → 4 → 2 → 1.

After k reductions, n / 2ᵏ ≈ 1, so k ≈ log₂ n. Iterative time is O(log n) and auxiliary space O(1); recursive search requires O(log n) call-stack space.

## 2. When to use binary search

### 2.1 Recognition signals

|**Keywords or condition**|**Possible pattern**|
|---|---|
|Sorted array; find target efficiently|Exact search|
|First / last occurrence|Boundary search|
|First element ≥ X / > X|Lower / upper bound|
|Rotated sorted array|Modified binary search|
|Find peak|Slope-based search|
|Minimum possible maximum|Minimum feasible answer|
|Maximum possible minimum|Maximum feasible answer|
|Minimum speed / capacity|Feasibility search|
|First / last valid position|First / last true|
|Monotonic condition; O(log n) required|Predicate search; verify elimination|

These are hints, not guarantees. Establish that discarding part of the search space is safe.

### 2.2 Monotonicity

A monotonic Boolean condition changes value at most once across an ordered domain. It may be all false or all true.

![Figure 4](images/Binary_Search_in_Python/figure-04.png)

**Figure 4.** The first-true and last-true boundaries locate the transition between invalid and valid candidates.

Examples: nums[i] >= target in a sorted array; can_finish(speed) when increasing speed helps; can_ship(capacity) when capacity increases. Rotated and peak problems may instead use structural elimination rather than a globally monotonic predicate.

## 3. Core templates

### Template 1 — Exact target search (closed interval)

```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

The interval contains every remaining candidate. A checked and rejected midpoint can be excluded.

### Template 2 — First true

```python
def first_true(low, high, condition):
    left, right = low, high
    answer = high + 1
    while left <= right:
        mid = left + (right - left) // 2
        if condition(mid):
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
    return answer
```

Returns high + 1 if no candidate is valid.

### Template 3 — Last true

```python
def last_true(low, high, condition):
    left, right = low, high
    answer = low - 1
    while left <= right:
        mid = left + (right - left) // 2
        if condition(mid):
            answer = mid
            left = mid + 1
        else:
            right = mid - 1
    return answer
```

Returns low - 1 if no candidate is valid.

|**Property**|**Exact**|**First true**|**Last true**|
|---|---|---|---|
|Goal|Find target|Minimum valid|Maximum valid|
|On success|Return mid|Continue left|Continue right|

|**Property**|**Exact**|**First true**|**Last true**|
|---|---|---|---|
|On failure|Compare|Search right|Search left|
|Condition|Equality|F F F T T|T T T F F|
|Usage|Lookup|Minimize|Maximize|

## 4. Pattern taxonomy

![Figure 5](images/Binary_Search_in_Python/figure-05.png)

**Figure 5.** Three main families: index search, structural search and answer-space search.

|**#**|**Pattern**|**Core idea**|
|---|---|---|
|1|Classic|Exact target|
|2|Lower bound|First element ≥ target|
|3|Upper bound|First element > target|
|4|First / last occurrence|Duplicate boundaries|
|5|Insertion position|Sorted insertion index|
|6|Rotated sorted array|Identify sorted half|
|7|Rotated minimum|Locate rotation boundary|
|8|Peak element|Follow slope|
|9|Single element|Pair alignment|
|10|Minimum feasible|Smallest feasible answer|
|11|Maximum feasible|Largest feasible answer|
|12|Mathematical|Numeric domain|
|13|Matrix|Virtual search space|
|14|Exponential|Discover boundary|
|15|Continuous|Approximate real answer|

## 5. Pattern 1 — Classic binary search

Use when a sorted array must be searched for an exact element. LeetCode 704 — Binary Search.

```python
nums = [-1, 0, 3, 5, 9, 12]
target = 9  # Output: 4
```

```python
def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

|**Iteration**|**Left**|**Right**|**Mid**|**Value**|**Decision**|
|---|---|---|---|---|---|
|1|0|5|2|3|Search right|
|2|3|5|4|9|Return 4|

Complexity: O(log n) time, O(1) space.

**Walkthrough on a longer array**

![Figure 6](images/Binary_Search_in_Python/figure-06.png)

**Figure 6.** A longer array with target 9: left = 0, right = 8, mid = 4, so 9 is found on the first step. Try another target and trace the boundaries manually.

## 6. Pattern 2 — Lower bound

Find the first index whose value is greater than or equal to the target. Example: [1, 2, 4, 4, 4, 6, 8], target 4 → 2.

![Figure 7](images/Binary_Search_in_Python/figure-07.png)

**Figure 7.** The first true position for nums[i] ≥ target is index 2.

```python
def lower_bound(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] >= target:
            right = mid
        else:
            left = mid + 1
    return left
```

Use a half-open interval [left, right). Equality does not terminate: another matching element may be further left. If all elements are smaller, return len(nums).

|**Left**|**Right**|**Mid**|**Value**|**Update**|
|---|---|---|---|---|
|0|7|3|4|right = 3|
|0|3|1|2|left = 2|
|2|3|2|4|right = 2|
|2|2|—|—|Return 2|

Applications: first occurrence, insertion, range queries, count smaller elements. Complexity: O(log n) time, O(1) space.

## 7. Pattern 3 — Upper bound

Find the first index whose value is strictly greater than the target. Example: [1, 2, 4, 4, 4, 6, 8], target 4 → 5.

![Figure 8](images/Binary_Search_in_Python/figure-08.png)

**Figure 8.** Upper bound skips every occurrence of the target.

```python
def upper_bound(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > target:
            right = mid
        else:
            left = mid + 1
    return left
```

|**Operation**|**Lower bound**|**Upper bound**|
|---|---|---|
|Condition|nums[mid] >= target|nums[mid] > target|
|On equality|Search left|Search right|

|**Operation**|**Lower bound**|**Upper bound**|
|---|---|---|
|Return|First ≥ target|First > target|
|Python|bisect_left|bisect_right|

Complexity: O(log n) time, O(1) space.

## 8. Pattern 4 — First and last occurrence

LeetCode 34 — Find First and Last Position of Element in Sorted Array. For nums = [5, 7, 7, 8, 8, 10], target = 8, return [3, 4].

![Figure 9](images/Binary_Search_in_Python/figure-09.png)

**Figure 9.** First occurrence is lower bound; last occurrence is upper bound minus one.

```python
from bisect import bisect_left, bisect_right
def search_range(nums, target):
    first = bisect_left(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = bisect_right(nums, target) - 1
    return [first, last]
def count_occurrences(nums, target):
    return bisect_right(nums, target) - bisect_left(nums, target)
```

|**Required result**|**Formula**|
|---|---|
|First occurrence|lower_bound(target), if present|
|Last occurrence|upper_bound(target) - 1, if present|
|Frequency|upper_bound - lower_bound|
|Count < X|lower_bound(X)|
|Count ≤ X|upper_bound(X)|
|Count > X|n - upper_bound(X)|
|Count ≥ X|n - lower_bound(X)|

Complexity: O(log n) time, O(1) space.

## 9. Pattern 5 — Search insertion position

LeetCode 35 — Search Insert Position. For nums = [1, 3, 5, 6], target 2 belongs at index 1.

![Figure 10](images/Binary_Search_in_Python/figure-10.png)

**Figure 10.** Insert 2 immediately before the first element greater than or equal to it.

```python
def search_insert(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left
# Equivalent:
from bisect import bisect_left
def search_insert(nums, target):
    return bisect_left(nums, target)
```

The insertion position is the lower bound. Finding it takes O(log n) time and O(1) space; actually inserting in a list can require O(n) time for shifting.

## 10. Pattern 6 — Search in a rotated sorted array

LeetCode 33. A sorted array has been rotated at an unknown pivot. Example: [4, 5, 6, 7, 0, 1, 2], target 0 → index 4. With distinct values, at least one half around mid is sorted. Identify it and check whether the target falls within its value range.

![Figure 11](images/Binary_Search_in_Python/figure-11.png)

**Figure 11.** Two ascending sections are separated by a rotation boundary.

```python
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
```

![Figure 12](images/Binary_Search_in_Python/figure-12.png)

**Figure 12.** Choose the sorted half, test membership and eliminate the opposite half. Go left means right = mid - 1; go right means left = mid + 1.

Complexity: O(log n) time, O(1) space.

### Variation — duplicates (LeetCode 81)

After the equality check, add this guard. Duplicates can make the sorted half ambiguous.

```python
if nums[left] == nums[mid] == nums[right]:
    left += 1
    right -= 1
    continue
```

The rest follows the same sorted-half logic. Worst-case time becomes O(n). LeetCode 81 expects a Boolean result rather than an index.

## 11. Pattern 7 — Minimum in a rotated array

LeetCode 153. For [4, 5, 6, 7, 0, 1, 2], the minimum is 0. Compare nums[mid] with nums[right] instead of a target.

![Figure 13](images/Binary_Search_in_Python/figure-13.png)

**Figure 13.** Since mid = 7 is greater than right = 2, the minimum is to the right of mid (rotation boundary).

```python
def find_min(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]
```

Use right = mid, not mid - 1, because mid may itself be the minimum. Assumes a nonempty array of distinct values. O(log n) time, O(1) space.

### With duplicates

```python
if nums[mid] > nums[right]:
    left = mid + 1
elif nums[mid] < nums[right]:
    right = mid
else:
    right -= 1
```

Worst-case time becomes O(n).

## 12. Pattern 8 — Peak element

LeetCode 162. For [1, 2, 3, 5, 6, 4, 2], index 4 is a peak. Compare adjacent elements; an increasing slope guarantees a peak to the right under the problem assumptions.

![Figure 14](images/Binary_Search_in_Python/figure-14.png)

**Figure 14.** The increasing and decreasing slopes meet at a peak. Comparing mid and mid + 1 selects a half containing a peak.

```python
def find_peak(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            right = mid
    return left
```

Assumes a nonempty array with distinct adjacent elements and imaginary negative-infinity endpoints. Returns any peak, not necessarily the global maximum. O(log n) time, O(1) space. Related: Peak Index in a Mountain Array; Find in Mountain Array.

## 13. Pattern 9 — Single element in a sorted array

LeetCode 540. Every value occurs twice except one. For [1, 1, 2, 3, 3, 4, 4, 8, 8], return 2.

![Figure 15](images/Binary_Search_in_Python/figure-15.png)

**Figure 15.** Before the single element, pairs start at even indices; afterward, they start at odd indices.

```python
def single_non_duplicate(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if mid % 2 == 1:
            mid -= 1
        if nums[mid] == nums[mid + 1]:
            left = mid + 2
        else:
            right = mid
    return nums[left]
```

An even-indexed matching pair means the single is to the right; a broken pair places it at mid or to the left. O(log n) time, O(1) space.

## 14. Pattern 10 — Minimum feasible answer

Search a range of possible answers instead of array indices. Recognition signals: minimum capacity, minimum speed, minimum days, smallest value satisfying a constraint, or minimize the maximum workload.

![Figure 16](images/Binary_Search_in_Python/figure-16.png)

**Figure 16.** Five steps for binary search on the answer.

![Figure 17](images/Binary_Search_in_Python/figure-17.png)

**Figure 17.** Find the first feasible candidate in a false-to-true sequence.

```python
def minimize_answer(low, high, can):
    left, right = low, high
    while left < right:
        mid = (left + right) // 2
        if can(mid):
            right = mid
        else:
            left = mid + 1
    return left
```

The convergence template requires a nonempty integer domain containing at least one feasible answer.

### Example 1 — Koko Eating Bananas (LeetCode 875)

Given piles = [3, 6, 7, 11] and h = 8, find the minimum integer eating speed. The answer is 4. Search from 1 to max(piles). At speed k, total hours are the sum of ceil(pile / k), computed as (pile + k - 1) // k.

![Figure 18](images/Binary_Search_in_Python/figure-18.png)

**Figure 18.** Required hours never increase as speed rises. The first speed satisfying the eight-hour limit is 4. Red = infeasible; green = feasible; dark green = optimal.

```python
def min_eating_speed(piles, h):
    def can_finish(k):
        hours = 0
        for pile in piles:
            hours += (pile + k - 1) // k
        return hours <= h
    left, right = 1, max(piles)
    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid
        else:
            left = mid + 1
    return left
```

|**Left**|**Right**|**Speed**|**Hours**|**Feasible?**|
|---|---|---|---|---|
|1|11|6|6|Yes|
|1|6|3|10|No|
|4|6|5|8|Yes|
|4|5|4|8|Yes|
|4|4|—|—|Return 4|

Time O(n log M) for M = max(piles) ≥ 2; auxiliary space O(1). Each feasibility check traverses all piles; the overall cost includes O(n) setup.

### Example 2 — Capacity to Ship Packages Within D Days (LeetCode 1011)

Given weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] and days = 5, find the minimum capacity preserving package order. Answer: 15.

|**Boundary**|**Value**|**Reason**|
|---|---|---|
|Minimum|max(weights)|Must carry heaviest package|

|**Boundary**|**Value**|**Reason**|
|---|---|---|
|Maximum|sum(weights)|Can carry everything in one day|

![Figure 19](images/Binary_Search_in_Python/figure-19.png)

**Figure 19.** Capacity 15 ships all packages in five days without changing their order. Segment widths represent package weights.

```python
def ship_within_days(weights, days):
    def can_ship(capacity):
        required_days = 1
        current_load = 0
        for weight in weights:
            if current_load + weight > capacity:
                required_days += 1
                current_load = 0
            current_load += weight
        return required_days <= days
    left = max(weights)
    right = sum(weights)
    while left < right:
        mid = (left + right) // 2
        if can_ship(mid):
            right = mid
        else:
            left = mid + 1
    return left
```

Time O(n(1 + log(S - M + 1))), where S = sum(weights), M = max(weights). A common looser bound is O(n log S) for S ≥ 2. Space O(1).

### Related — Split Array Largest Sum (LeetCode 410)

Split nonnegative integers into k nonempty contiguous subarrays and minimize the largest sum. With the usual constraints, a partition of at most k groups can be refined into exactly k groups without increasing the largest sum.

```python
def split_array(nums, k):
    return ship_within_days(nums, k)
```

## 15. Pattern 11 — Maximum feasible answer

Recognition signals: maximize the minimum distance, maximum products, maximum allowable workload, or largest value satisfying a constraint.

![Figure 20](images/Binary_Search_in_Python/figure-20.png)

**Figure 20.** Find the last valid candidate before the condition turns false.

```python
def maximize_answer(low, high, can):
    left, right = low, high
    while left < right:
        mid = (left + right + 1) // 2
        if can(mid):
            left = mid
        else:
            right = mid - 1
    return left
```

Assumes at least one feasible candidate. When left = 4 and right = 5, a lower midpoint equals 4, so left = mid can stall. The upper midpoint equals 5 and guarantees progress.

### Example — Magnetic Force Between Two Balls (LeetCode 1552)

Also called Aggressive Cows. For position = [1, 2, 3, 4, 7], m = 3, maximize the minimum pairwise distance. Answer: 3.

![Figure 21](images/Binary_Search_in_Python/figure-21.png)

**Figure 21.** A minimum distance of 3 permits three balls, but requiring 4 permits only two.

```python
def max_distance(position, m):
    position.sort()
    def can_place(distance):
        count = 1
        last = position[0]
        for i in range(1, len(position)):
            if position[i] - last >= distance:
                count += 1
                last = position[i]
                if count >= m:
                    return True
        return count >= m
    left = 1
    right = position[-1] - position[0]
    while left < right:
        mid = (left + right + 1) // 2
        if can_place(mid):
            left = mid
        else:
            right = mid - 1
    return left
```

Greedily choose the earliest position meeting the distance requirement. Assumes distinct positions and at least two balls. Time O(n log n + n log D), where D is the position span; feasibility space O(1). Python sorting may use O(n) auxiliary space.

|**Property**|**Minimum feasible**|**Maximum feasible**|
|---|---|---|
|Objective|Minimize X|Maximize X|
|Predicate|F F F T T|T T T F F|
|On valid|Search left|Search right|
|Midpoint|(l + r) // 2|(l + r + 1) // 2|
|Valid update|right = mid|left = mid|
|Invalid update|left = mid + 1|right = mid - 1|
|Example|Koko|Magnetic Force|

## 16. Pattern 12 — Mathematical binary search

Search directly over numbers. LeetCode 69 — Sqrt(x): find the greatest integer k satisfying k² ≤ x. For x = 27, answer = 5.

![Figure 22](images/Binary_Search_in_Python/figure-22.png)

**Figure 22.** 5² ≤ 27 but 6² > 27, so the integer square root is 5.

```python
def my_sqrt(x):
    left, right = 0, x
    while left < right:
        mid = (left + right + 1) // 2
        if mid * mid <= x:
            left = mid
        else:
            right = mid - 1
    return left
```

Domain [0, x], predicate mid * mid <= x. Time O(log x) for x ≥ 2, space O(1) under unit-cost arithmetic. x = 0 and 1 take constant time. Related: perfect square, integer nth roots, triangular numbers, arranging coins.

## 17. Pattern 13 — Binary search in a 2D matrix

### Case 1 — Globally sorted matrix (LeetCode 74)

Rows are sorted, and the first element in each row exceeds the last element of the previous row. Treat the matrix as a virtual one-dimensional sorted array.

![Figure 23](images/Binary_Search_in_Python/figure-23.png)

**Figure 23.** Flattened index 6 maps to matrix[1][2]; no new array is created.

Convert mid to row = mid // cols and col = mid % cols.

```python
def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return False
    rows = len(matrix)
    cols = len(matrix[0])
    left, right = 0, rows * cols - 1
    while left <= right:
        mid = (left + right) // 2
        row = mid // cols
        col = mid % cols
        value = matrix[row][col]
        if value == target:
            return True
        elif value < target:
            left = mid + 1
        else:
            right = mid - 1
    return False
```

Example target 16 → True. Time O(log(mn)), auxiliary space O(1).

**Case 2 — Rows and columns independently sorted (LeetCode 240)**

Flattening does not yield a sorted array, so use staircase search starting from the top-right corner.

![Figure 24](images/Binary_Search_in_Python/figure-24.png)

**Figure 24.** Staircase search eliminates a row or column at a time.

```python
def search_matrix_ii(matrix, target):
    if not matrix or not matrix[0]:
        return False
    row = 0
    col = len(matrix[0]) - 1
    while row < len(matrix) and col >= 0:
        value = matrix[row][col]
        if value == target:
            return True
        elif value > target:
            col -= 1
        else:
            row += 1
    return False
```

Time O(m+n), space O(1). An alternative is to binary search each row in O(m log n); preference depends on matrix dimensions.

## 18. Pattern 14 — Exponential search

Use when the search range is unknown or to establish a nearby upper bound. Double the boundary: 1, 2, 4, 8, 16, 32, ... . Once bracketed, perform binary search.

![Figure 25](images/Binary_Search_in_Python/figure-25.png)

**Figure 25.** Exponential growth brackets the target before binary search. If index 16 was tested and is too small, search indices 17 through 32.

```python
def exponential_search(nums, target):
    n = len(nums)
    if n == 0:
        return -1
    if nums[0] == target:
        return 0
    bound = 1
    while bound < n and nums[bound] < target:
        bound *= 2
    left = bound // 2
    right = min(bound, n - 1)
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

For an unknown-length array, replace len and direct indexing with a bounded-access reader. If present at index i ≥ 1, time O(log(i+1)); index 0 takes constant time. Worst case O(log n), auxiliary space O(1). The code conservatively includes the previous tested boundary.

## 19. Pattern 15 — Continuous binary search

Use when the answer is real-valued and must be approximated to a tolerance: square roots, bracketed continuous roots, and continuous feasibility thresholds. Example: √10 ≈ 3.16227766017.

![Figure 26](images/Binary_Search_in_Python/figure-26.png)

**Figure 26.** Successive intervals shrink around the root; orange marks the midpoint and green marks the root.

```python
def sqrt_float(x, iterations=100):
    if x < 0:
        raise ValueError("x must be non-negative")
    if x == 0:
        return 0.0
    left = 0.0
    right = max(1.0, x)
    for _ in range(iterations):
        mid = left + (right - left) / 2
        if mid <= x / mid:
            left = mid
        else:
            right = mid
    return left + (right - left) / 2
```

Fixed iterations suit ordinary bounded finite inputs; division avoids squaring large midpoints. Extremely small or large values may need scaled bounds or more iterations.

### Tolerance-based alternative

```python
while right - left > epsilon:
    mid = left + (right - left) / 2
    if mid == left or mid == right:
        break
    if condition(mid):
        right = mid
    else:
        left = mid
```

Assumes a false-to-true condition and valid bracket. The midpoint guard prevents stagnation from floating-point rounding. Ideal iteration count O(log₂(W/ε)) for initial width W and precision ε, with W > ε > 0. Precision is limited by floating-point representation.

## 20. Python’s built-in bisect module

```python
from bisect import bisect_left, bisect_right, insort
```

### 20.1 bisect_left and 20.2 bisect_right

```python
nums = [1, 2, 4, 4, 4, 6, 8]
bisect_left(nums, 4)   # 2: first value >= 4
bisect_right(nums, 4)  # 5: first value > 4
```

![Figure 27](images/Binary_Search_in_Python/figure-27.png)

**Figure 27.** Bounds for target 4: the target occupies indices 2 through 4. If absent, both bounds equal the insertion index.

### 20.3 insort

```python
nums = [1, 3, 5, 7]
insort(nums, 4)
print(nums)  # [1, 3, 4, 5, 7]
```

### 20.4 Exact search using bisect

```python
def binary_search(nums, target):
    i = bisect_left(nums, target)
    if i < len(nums) and nums[i] == target:
        return i
    return -1
```

### 20.5 Count values in a range

```python
def count_in_range(nums, low, high):
    if low > high:
        return 0
    return bisect_right(nums, high) - bisect_left(nums, low)
# Example: count_in_range([1, 2, 3, 4, 4, 5, 6], 3, 5) == 4
```

|**Operation**|**Time**|**Auxiliary space**|
|---|---|---|
|bisect_left|O(log n)|O(1)|
|bisect_right|O(log n)|O(1)|
|insort|O(n)|Typically O(1), excluding list growth|
|Range count|O(log n)|O(1)|

Master manual binary search before relying on bisect; advanced patterns need elimination logic.

## 21. Binary search with other techniques

|**Combination**|**Purpose**|**Example**|
|---|---|---|
|Greedy|Validate candidate|Shipping / Aggressive Cows|
|Sorting|Order the domain|Successful Pairs|
|Prefix sum|Cumulative queries|Nonnegative range sums|
|Sliding window|Check feasible window size|Repeated substrings|
|Hashing|Validate existence|Longest Duplicate Substring (handle<br>collisions)|
|BFS / DFS|Check threshold connectivity|Path With Minimum Effort|
|Dynamic programming|Optimize thresholds / transitions|Threshold-based DP|
|LIS|Optimize subsequence construction|Longest Increasing Subsequence|

### Example — Longest Increasing Subsequence (LeetCode 300)

Traditional DP is O(n²); binary search improves it to O(n log n).

```python
from bisect import bisect_left
def length_of_lis(nums):
    tails = []
    for num in nums:
        i = bisect_left(tails, num)
        if i == len(tails):
            tails.append(num)
        else:
            tails[i] = num
    return len(tails)
```

Example: [10, 9, 2, 5, 3, 7, 101, 18] → 4.

|**Current number**|**tails**|
|---|---|
|10|[10]|
|9|[9]|
|2|[2]|
|5|[2, 5]|
|3|[2, 3]|
|7|[2, 3, 7]|
|101|[2, 3, 7, 101]|
|18|[2, 3, 7, 18]|

tails[i] is the smallest ending value of an increasing subsequence of length i + 1 among processed elements. It remains sorted but is not necessarily a real subsequence. Time O(n log n), space O(n).

## 22. Choosing the correct binary search pattern

Use this decision tree to identify a suitable template. A sorted input is one possible signal; answer domains can also be ordered.

![Figure 28](images/Binary_Search_in_Python/figure-28.png)

**Figure 28.** Choose exact, boundary, answer-space or structural search. Structural examples include rotated arrays, peaks and pair alignment; without a safe elimination rule, use another method.

## 23. Step-by-step problem-solving framework

|**Step**|**Question**|**Koko example**|
|---|---|---|
|1|What am I searching for?|Eating speed|
|2|What is the search space?|1 to max(piles)|
|3|What determines validity?|Hours ≤ h|
|4|Is there monotonicity or safe elimination?|Higher speed never requires more hours|
|5|Exact, minimum or maximum?|Minimum|
|6|Which boundary update guarantees progress?|Valid: right = mid; invalid: left = mid + 1|

Write down the meaning of left and right before implementing the loop.

## 24. Common binary search mistakes

### 1 — Mixing interval conventions

```python
# Closed interval
left, right = 0, len(nums) - 1
while left <= right:
    ...
# Half-open interval
left, right = 0, len(nums)
while left < right:
    ...
```

Both conventions work when initialization, updates and loop conditions are compatible.

### 2 — Infinite loops

```python
# Wrong if retaining the midpoint on the left
mid = (left + right) // 2
left = mid
# Correct upper midpoint
mid = (left + right + 1) // 2
```

When left = 3 and right = 4, a lower midpoint of 3 causes stagnation.

### 3 — Excluding a potential answer

```python
# Wrong for the lower-bound convergence template
if nums[mid] >= target:
    right = mid - 1
# Correct
if nums[mid] >= target:
    right = mid
```

The midpoint might be the answer. A closed-interval search that records candidates or derives the final insertion boundary can legitimately use mid - 1.

### 4 — Returning immediately for duplicates

```python
if nums[mid] == target:
    return mid
```

Correct for an arbitrary match, not a first or last occurrence. Continue toward the required boundary.

### 5 — Nonmonotonic conditions

Check whether the predicate changes truth value at most once.

![Figure 29](images/Binary_Search_in_Python/figure-29.png)

**Figure 29.** Without a monotonic predicate or other safe elimination property, discarding half may remove the answer.

### 6 — Incorrect answer boundaries

```python
left = max(weights)
right = sum(weights)
```

For shipping, the maximum weight is a natural lower bound; a smaller candidate cannot carry that package. An upper bound that is too small can exclude all feasible answers.

### 7 — Incorrect complexity

For R integer candidates and a feasibility check costing O(f(n)), time is O(f(n) log(R+1)), plus setup. Koko scans all piles per check, giving O(n log M) for M ≥ 2.

### 8 — Inefficient Python operations

```python
nums = nums[:mid]  # Avoid repeated list slicing
```

List slices copy elements. Repeated slicing can increase time to O(n) and auxiliary space to O(n). Use index pointers instead.

## 25. Important edge cases

|**Test case**|**Example**|**Verify**|
|---|---|---|
|Empty|[]|No invalid access|
|Single|[5]|Match or rejection|
|Two elements|[1, 3]|Progress|
|Target at start|[1, 2, 3], target 1|Left boundary|
|Target at end|[1, 2, 3], target 3|Right boundary|
|Target absent|[1, 3, 5], target 4|Failure or insertion|
|All duplicates|[4, 4, 4]|Correct boundaries|
|Below min|Target 0, positive list|Lower bound 0|
|Above max|Target 10, list max < 10|Lower bound n|
|Unrotated|[1, 2, 3, 4]|Rotated search works|
|No feasible|All false|Sentinel|
|All feasible|All true|Correct extreme|
|Only one feasible|Boundary at either end|Off-by-one checks|
|Large numeric domain|Up to 10¹⁸|Efficient search|

Not every problem allows every edge case. Follow its constraints.

## 26. Complexity cheat sheet

|**Pattern**|**Time**|**Auxiliary space**|
|---|---|---|
|Classic|O(log n)|O(1)|
|Recursive|O(log n)|O(log n)|
|Lower / upper bound|O(log n)|O(1)|
|First / last occurrence|O(log n)|O(1)|
|Rotated distinct|O(log n)|O(1)|
|Rotated duplicates|O(n) worst case|O(1)|
|Peak|O(log n)|O(1)|
|Single nonduplicate|O(log n)|O(1)|
|Globally sorted matrix|O(log(mn))|O(1)|
|Answer search|O(f(n) log(R+1))|Depends on checker|
|Exponential|O(log(i+1))*|O(1)|
|Continuous|O(f(n) log(W/ε))**|Depends on checker|
|LIS|O(n log n)|O(n)|

R = integer candidates; f(n) = check cost; i = target index; W = initial width. * Present target at i ≥ 1, constant at zero. ** Ideal arithmetic, W > ε > 0.

## 27. Recommended practice problems

Practice by pattern, from search mechanics to advanced answer-space reasoning. Mark each problem as complete after solving it independently and explaining the invariant.

**Practice progress**

0 / 30 completed

**Figure 30.** Printable starting state: 0 of 30. Track progress using the checkboxes below.

**Level 1 — Fundamentals**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|□|704|Binary Search|Easy|
|□|35|Search Insert Position|Easy|
|□|69|Sqrt(x)|Easy|
|□|367|Valid Perfect Square|Easy|
|□|278|First Bad Version|Easy|
|□|744|Find Smallest Letter Greater Than Target|Easy|

**Level 2 — Boundaries and structural search**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|□|34|Find First and Last Position of Element in Sorted Array|Medium|
|□|33|Search in Rotated Sorted Array|Medium|
|□|81|Search in Rotated Sorted Array II|Medium|
|□|153|Find Minimum in Rotated Sorted Array|Medium|
|□|162|Find Peak Element|Medium|
|□|852|Peak Index in a Mountain Array|Medium|
|□|540|Single Element in a Sorted Array|Medium|
|□|74|Search a 2D Matrix|Medium|

**Level 3 — Binary search on answer**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|□|875|Koko Eating Bananas|Medium|
|□|1011|Capacity To Ship Packages Within D Days|Medium|
|□|1283|Find the Smallest Divisor Given a Threshold|Medium|
|□|1482|Minimum Number of Days to Make m Bouquets|Medium|
|□|1552|Magnetic Force Between Two Balls|Medium|
|□|1760|Minimum Limit of Balls in a Bag|Medium|
|□|2226|Maximum Candies Allocated to K Children|Medium|
|□|410|Split Array Largest Sum|Hard|

**Level 4 — Advanced combinations**

|**Done**|**ID**|**Problem**|**Difficulty**|
|---|---|---|---|
|□|300|Longest Increasing Subsequence|Medium|
|□|2300|Successful Pairs of Spells and Potions|Medium|
|□|1631|Path With Minimum Effort|Medium|
|□|378|Kth Smallest Element in a Sorted Matrix|Medium|
|□|719|Find K-th Smallest Pair Distance|Hard|
|□|154|Find Minimum in Rotated Sorted Array II|Hard|
|□|4|Median of Two Sorted Arrays|Hard|
|□|1095|Find in Mountain Array|Hard|

## 28. Suggested seven-day learning roadmap

Use the daily sequence below to plan practice and revision.

![Figure 31](images/Binary_Search_in_Python/figure-31.png)

**Figure 31.** A suggested seven-day study plan. Adjust the pace and spend more time on feasibility functions as needed.

## 29. Final revision cheat sheet

Five templates to memorize. These are function-body snippets; supply nums, target, low, high or can as appropriate.

### 1 — Exact search

```python
l, r = 0, len(nums) - 1
while l <= r:
    m = (l + r) // 2
    if nums[m] == target:
        return m
    elif nums[m] < target:
        l = m + 1
    else:
        r = m - 1
return -1
```

### 2 — Lower bound

```python
l, r = 0, len(nums)
while l < r:
    m = (l + r) // 2
    if nums[m] >= target:
        r = m
    else:
        l = m + 1
return l
```

### 3 — Upper bound

```python
l, r = 0, len(nums)
while l < r:
    m = (l + r) // 2
    if nums[m] > target:
        r = m
    else:
        l = m + 1
return l
```

### 4 — Minimum feasible

```python
l, r = low, high
while l < r:
    m = (l + r) // 2
    if can(m):
        r = m
    else:
        l = m + 1
return l
```

### 5 — Maximum feasible

```python
l, r = low, high
while l < r:
    m = (l + r + 1) // 2
    if can(m):
        l = m
    else:
        r = m - 1
return l
```

The last two templates require a nonempty interval containing at least one feasible answer.

### Boundary update rules

|**Situation**|**Update**|
|---|---|
|Mid excluded; search right|left = mid + 1|
|Mid excluded; search left|right = mid - 1|
|Mid possible; search left|right = mid|
|Mid possible; search right|left = mid|
|Retain midpoint on the left|Use upper middle|
|Retain midpoint on the right|Use lower middle|

### Pattern recognition in one table

|**Problem asks for**|**Think of**|
|---|---|
|Find X|Exact search|
|First element ≥ X|Lower bound|
|First element > X|Upper bound|
|Count occurrences|Upper bound − lower bound|
|Insertion index|Lower bound|
|Search rotated array|Identify sorted half|
|Rotated minimum|Compare mid with right|
|Peak|Compare mid with next|
|Unpaired element|Index parity|
|Minimize maximum|First feasible|
|Maximize minimum|Last feasible|
|Integer root|Numeric search|
|Precise real value|Continuous search|
|Unknown boundary|Exponential search|

## 30. Mastery checklist

Use the following checklist to assess your understanding of each skill.

**Binary search mastery** 0 / 14 completed

**Figure 32.** Printable initial state: 0 of 14 skills mastered. Mark each item after demonstrating it independently.

|**Done**|**Skill**|
|---|---|
|□|Implement classic binary search without assistance.|
|□|Understand closed and half-open intervals.|
|□|Implement lower and upper bounds.|
|□|Find first and last occurrence of duplicates.|
|□|Know when to use mid, mid + 1 and mid - 1.|
|□|Prevent infinite loops using the correct midpoint.|
|□|Search a rotated sorted array.|
|□|Solve peak and pair-alignment problems.|
|□|Recognize a monotonic feasibility condition.|
|□|Determine answer-space boundaries.|
|□|Write minimum and maximum feasible templates.|
|□|Combine binary search with greedy, hashing, graphs and DP.|
|□|Calculate complexity including feasibility checks.|
|□|Solve unfamiliar problems without memorizing solutions.|

## 31. Final mental model

Every binary search follows the same elimination cycle.

![Figure 33](images/Binary_Search_in_Python/figure-33.png)

**Figure 33.** The essence of binary search is a repeated, justified reduction in the remaining candidates.

**Beginner:** Binary search finds an element in a sorted array. **Intermediate:** Binary search finds boundaries in an ordered space. **Advanced:** Binary search finds the optimal answer using monotonic feasibility or another safe elimination property.

Master the underlying patterns, invariants and boundary updates rather than memorizing solutions to all 30 practice problems. The central test is whether evaluating the middle candidate proves that a substantial part of the remaining space cannot contain the answer.
