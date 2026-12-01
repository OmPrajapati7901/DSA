# Two Pointers

### Complete DSA guide in Python

A structured, pattern-based reference for recognizing, deriving, implementing and analyzing pointer algorithms.

**11 major patterns** · **34 roadmap problems** · **36 captioned figures**

#### Contents

|1. Fundamentals and intuition|2|
|---|---|
|2. Major patterns — overview|4|
|3. Detailed pattern-by-pattern explanation|5|
|4. Additional important subpatterns|29|
|5. Recognize Two Pointers in unfamiliar problems|32|
|6. Derive an optimal solution independently|32|
|7. Common mistakes and pitfalls|34|
|8. Two Pointers vs. other DSA techniques|35|
|9. Pattern-based practice roadmap|36|
|10. Test your pattern recognition|37|
|11. Quick revision cheat sheet|39|
|12. Final mental model|41|

Static report edition. Interactive demonstrations are represented by complete worked sequences for the example inputs; the adjustable target and live progress controls are replaced by printable illustrations and checklists.

## 1. Fundamentals and intuition

**Difficulty:** Beginner to advanced. **Prerequisites:** Arrays, strings, sorting, linked lists, time and space complexity.

The goal is to recognize Two Pointers problems, derive optimal solutions independently, and build reusable coding templates rather than memorize individual solutions.

#### 1.1 What is Two Pointers?

Two Pointers uses two indices or references to traverse a data structure in a coordinated manner. Instead of repeatedly examining every possible combination, pointers move intelligently based on conditions. They can start at opposite ends and move inward; start at the same end; move at different speeds; traverse different structures; maintain the boundaries of a contiguous range; or maintain partitions.

#### 1.2 Why use it?

Given a sorted array `nums = [1, 2, 4, 6, 8, 10]` and `target = 10` , find two numbers whose sum is the target.

##### Brute force

```python
def two_sum(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    return [-1, -1]
```

Time: O(n²). Space: O(1). Many combinations are unnecessary.

##### Two Pointers

Sorted order lets us eliminate candidates instead of checking them all.

![Figure 1](images/Two_Pointers_Complete_DSA_Guide/figure-01.png)

**Figure 1.** Sorted pair search: each comparison safely eliminates one boundary.

```python
def two_sum(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        elif total < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]
```

Time: O(n). Auxiliary space: O(1).

#### 1.3 Mathematical intuition

Let S = a[left] + a[right], where a is sorted ascending.

**If S < target:** for every remaining index j, a[left] + a[j] ≤ a[left] + a[right] < target. Even the largest remaining partner is too small. Discard left ( `left += 1` ).

**If S > target:** for every remaining i, a[i] + a[right] ≥ a[left] + a[right] > target. Even the smallest remaining partner is too large. Discard right ( `right -= 1` ).

**Core principle:** every pointer movement must be justified by a rule that safely eliminates unnecessary work.

#### 1.4 Performance improvement

![Figure 2](images/Two_Pointers_Complete_DSA_Guide/figure-02.png)

**Figure 2.** Worst-case pair checks for 1,000 sorted elements; bars share a linear scale.

#### 1.5 When to use Two Pointers

|**Signal**|**Reason**|
|---|---|
|Sorted array|Ordering enables elimination|
|Pairs or triplets|Avoid repeated combinations|
|Opposite-end comparisons|Natural inward traversal|
|In-place modifications|Separate reading and writing|
|Contiguous subarrays|Maintain a moving range|
|Linked lists|Maintain relative positions|
|Two sorted sequences|Process both incrementally|
|Grouping by condition|Maintain partition boundaries|

#### 1.6 When to avoid it

|**Situation**|**Better alternative**|
|---|---|
|Unsorted Two Sum requiring original indices|Hash map|
|Exact subarray sum with arbitrary negative numbers|Prefix sum + hashing|
|Repeated random searches in sorted data|Binary search|
|Non-monotonic optimization|Dynamic programming or other techniques|
|Next greater element|Monotonic stack|
|No safe elimination rule|Hashing or exhaustive search|

Sorting an unsorted array first can increase total time to O(n log n).

#### 1.7 Fundamental operations

|**Operation**|**Complexity**|
|---|---|
|Initialize or move a pointer|O(1)|
|Access, compare or swap array elements|O(1)|
|Complete monotonic traversal|O(n)|
|Traverse two arrays|O(n + m)|
|Sorting then Two Pointers|O(n log n)|

Generally O(1) auxiliary space, except for extra state, preprocessing, recursion or output.

## 2. Major patterns — overview

|**Pattern**|**Recognition signals**|**Core idea / classic problem**|**Time**|
|---|---|---|---|
|1. Opposite<br>direction|Sorted array, target pair|Eliminate candidates / Two Sum II|O(n)|
|2. Symmetric|Palindrome, reverse|Mirrored comparison / Valid Palindrome|O(n)|
|3. Greedy|Boundary optimization|Discard inferior boundary / Container With Most<br>Water|O(n)|
|4. Read and write|In-place removal|Compact / Move Zeroes|O(n)|
|5. Fast and slow|Cycle, middle|Different speeds / Linked List Cycle|O(n)|
|6. Fixed gap|Kth from end|Constant distance / Remove Nth Node|O(n)|
|7. Parallel|Two sequences|Advance independently / Merge Sorted Array|O(n+m)|
|8. Sliding window|Contiguous range|Maintain validity / Minimum Size Subarray Sum|O(n)|
|9. Partitioning|Group elements|Maintain regions / Sort Colors|O(n)|

|**Pattern**|**Recognition signals**|**Core idea / classic problem**|**Time**|
|---|---|---|---|
|10. K-Sum|Unique triplets or|Reduce to Two Sum / 3Sum|O(n²) for|
||quadruplets||3Sum|
|11. Counting|Count valid combinations|Count groups / Pair Sum Less Than Target|O(n)|

Assumes constant-time pointer updates and any required preprocessing is complete, except where noted.

#### 2.1 Visual pattern map

![Figure 3](images/Two_Pointers_Complete_DSA_Guide/figure-03.png)

**Figure 3.** Five common pointer arrangements: inward, read/write, speed, gap and range.

## 3. Detailed pattern-by-pattern explanation

#### Pattern 1 — Opposite direction (beginner)

##### 3.1 Core intuition

Start at opposite ends and move inward according to a condition that eliminates invalid candidates. A sorted array gives a monotonic relationship: moving left rightward increases or maintains its value; moving right leftward decreases or maintains its value.

##### 3.2 Recognition signals

Sorted array; find two numbers; pair with a sum or difference; closest pair; count pairs; unique pairs. A difference problem may instead need same-direction pointers (section 4.2).

##### 3.3 General template

```python
left = 0
right = len(nums) - 1
while left < right:
    if condition_satisfied:
        # Record or return answer; ensure progress
        break
    elif need_larger_value:
        left += 1
    else:
        right -= 1
```

Every iteration must terminate or move a pointer.

##### 3.4 Classic problem: Two Sum II (LC 167)

Given a sorted array, return the 1-based indices of two elements whose sum equals target.

```python
def twoSum(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        elif total < target:
            left += 1
        else:
            right -= 1
    return []
```

![Figure 4](images/Two_Pointers_Complete_DSA_Guide/figure-04.png)

**Figure 4.** Static version of the interactive Two Sum walkthrough, using target 10.

Each iteration reduces the distance between pointers by one. Initially it is n−1, so there are at most n−1 iterations. Time O(n), auxiliary space O(1).

##### Subpattern: Pair closest to a target

```python
def closest_pair(nums, target):
    if len(nums) < 2:
        return None
    left, right = 0, len(nums) - 1
    best_diff = float("inf")
    best_pair = None
    while left < right:
        total = nums[left] + nums[right]
        diff = abs(total - target)
        if diff < best_diff:
            best_diff = diff
            best_pair = (nums[left], nums[right])
        if total < target:
            left += 1
        elif total > target:
            right -= 1
        else:
            break
    return best_pair
```

Assumes sorted input. Discarded pairs cannot improve on the current boundary pair on the relevant side of the target.

**Practice:** 167 Two Sum II (M); 633 Sum of Square Numbers (M); 881 Boats to Save People (M); 16 3Sum Closest (M); 977 Squares of a Sorted Array (E).

#### Pattern 2 — Symmetric traversal (beginner)

##### 3.5 Core intuition

For a sequence of length n, the symmetric index to i is j = n−1−i. No sorted data is required.

![Figure 5](images/Two_Pointers_Complete_DSA_Guide/figure-05.png)

**Figure 5.** A palindrome has matching mirrored positions; the center needs no pair.

##### 3.6 Recognition signals

Palindromes, reversing arrays or strings, mirrored positions, symmetry checks, beginning/end comparisons.

##### 3.7 Classic problem: Valid Palindrome (LC 125)

Ignore non-alphanumeric characters and letter case.

```python
def isPalindrome(s):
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

`"A man, a plan, a canal: Panama"` returns True. Invariant: all relevant characters outside the boundaries have been verified. Time O(n), space O(1); a cleaned copy instead uses O(n) space.

##### 3.8 In-place reversal (LC 344)

```python
def reverseString(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
```

![Figure 6](images/Two_Pointers_Complete_DSA_Guide/figure-06.png)

**Figure 6.** In-place string reversal using mirrored swaps.

##### 3.9 Palindrome with at most one deletion (LC 680)

At the first mismatch, check the two possibilities: deleting left or right.

```python
def validPalindrome(s):
    def check(left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return (check(left + 1, right)
                    or check(left, right - 1))
        left += 1
        right -= 1
    return True
```

Time O(n), space O(1).

**Practice:** 125 Valid Palindrome (E); 344 Reverse String (E); 345 Reverse Vowels of a String (E); 680 Valid Palindrome II (E).

#### Pattern 3 — Greedy Two Pointers (intermediate)

##### 3.10 Core intuition

Choose a pointer to discard using a proof that retaining it cannot yield a better answer, not just a target comparison.

##### 3.11 Container With Most Water (LC 11)

Area = (right − left) × min(height[left], height[right]).

![Figure 7](images/Two_Pointers_Complete_DSA_Guide/figure-07.png)

**Figure 7.** Maximum water container: boundaries at indices 1 and 8 give area 49.

Brute force tests every pair (O(n²)). Start with the widest container, record the area, then discard the shorter line.

```python
def maxArea(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        best = max(best, width * h)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best
```

##### 3.12 Why move the shorter pointer?

Suppose h[left] ≤ h[right]. Current area A = (right−left) × h[left]. For any interior right position j, A′ = (j−left) × min(h[left], h[j]). Since j−left < right−left and min(h[left], h[j]) ≤ h[left], A′ ≤ A. Thus every narrower container using the current left boundary is no better. Discard it safely. This is a greedy elimination proof, not a heuristic.

Time O(n), space O(1).

##### 3.13 Trapping Rain Water (LC 42)

water[i] = min(leftMax[i], rightMax[i]) − height[i].

![Figure 8](images/Two_Pointers_Complete_DSA_Guide/figure-08.png)

**Figure 8.** Six units of trapped rainwater across the elevation profile.

Precomputed maximum arrays work, but Two Pointers avoids their extra memory.

```python
def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left <= right:
        if left_max <= right_max:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
```

If left_max ≤ right_max, a sufficiently tall right-side boundary is known. The current left element either traps water determined by left_max or becomes a new maximum, trapping no water. The symmetric rule holds for the right side.

|**Approach**|**Time**|**Space**|
|---|---|---|
|Search maxima for every index|O(n²)|O(1)|
|Precomputed maxima|O(n)|O(n)|
|Two Pointers|O(n)|O(1)|

**Practice:** 11 Container With Most Water (M); 881 Boats to Save People (M); 948 Bag of Tokens (M); 42 Trapping Rain Water (H).

#### Pattern 4 — Read and write (beginner)

##### 3.14 Core intuition

Read examines input; write is the next accepted output position. Both move in the same direction. This is inplace compaction.

![Figure 9](images/Two_Pointers_Complete_DSA_Guide/figure-09.png)

**Figure 9.** Read scans the input; write identifies the next accepted position.

##### 3.15 Recognition signals

Remove duplicates or certain elements, move zeros, filter in place, preserve relative order, return a new logical length.

##### 3.16 General template

```python
def compact(nums):
    write = 0
    for read in range(len(nums)):
        if should_keep(nums[read]):
            nums[write] = nums[read]
            write += 1
    return write
```

Invariant: `nums[:write]` holds exactly the accepted values from the processed portion, in their original order. Write never gets ahead of read, so unread data is safe.

##### 3.17 Remove Duplicates from Sorted Array (LC 26)

```python
def removeDuplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```

Dry run: `[1, 1, 2, 2, 3]` .

|**Read**|**Value**|**Action**|**Write after**|**Valid prefix**|
|---|---|---|---|---|
|1|1|Skip|1|[1]|
|2|2|Write at 1|2|[1, 2]|
|3|2|Skip|2|[1, 2]|
|4|3|Write at 2|3|[1, 2, 3]|

Return 3. Beyond the logical length, values do not matter. Time O(n), space O(1).

##### 3.18 Move Zeroes (LC 283)

Move zeros to the end, preserving nonzero relative order.

```python
def moveZeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
```

![Figure 10](images/Two_Pointers_Complete_DSA_Guide/figure-10.png)

**Figure 10.** Stable compaction moves nonzero elements to the front.

##### 3.19 Allow at most K duplicates (LC 80)

|`def`|`removeDuplicatesK(nums, k):`|
|---|---|
||`if k <= 0:`|
||`return 0`|
||`write = 0`|
||`for num in nums:`|
||`if write < k or num != nums[write - k]:`|
||`nums[write] = num`|
||`write += 1`|
||`return write`|

`[1, 1, 1, 2, 2, 3]` , k=2 → valid prefix `[1, 1, 2, 2, 3]` . Sorted order allows comparing to the element k slots behind write to determine whether the quota is filled.

**Practice:** 26 Remove Duplicates from Sorted Array (E); 27 Remove Element (E); 283 Move Zeroes (E); 80 Remove Duplicates from Sorted Array II (M); 443 String Compression (M).

#### Pattern 5 — Fast and slow (intermediate)

##### 3.20 Core intuition

Traverse the same structure at different speeds, usually `slow = slow.next` and `fast = fast.next.next` . Useful for linked lists, where random access is unavailable.

##### 3.21 Recognition signals

Cycle detection, middle node, cycle entry, repeated states, eventually repeating sequences.

##### 3.22 Middle of the Linked List (LC 876)

![Figure 11](images/Two_Pointers_Complete_DSA_Guide/figure-11.png)

**Figure 11.** The fast pointer moves twice as quickly and the slow pointer reaches the middle.

```python
def middleNode(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

After k iterations slow travels k steps and fast travels 2k. At termination slow has traveled about half the length. On even-length lists the implementation returns the second middle. Time O(n), space O(1).

##### 3.23 Linked List Cycle (LC 141) — Floyd's algorithm

![Figure 12](images/Two_Pointers_Complete_DSA_Guide/figure-12.png)

**Figure 12.** Once both pointers are inside a cycle, the fast pointer eventually catches the slow pointer.

```python
def hasCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

Inside a cycle of length C, fast gains one node on slow each iteration. Relative distance changes by one modulo C. After at most C further iterations they meet. If no cycle exists fast reaches None.

##### 3.24 Find the cycle entry (LC 142)

After detecting the cycle, reset one pointer to the head and move both one step at a time until they meet.

```python
def detectCycle(head):
    slow = fast = head
    # Phase 1: detect a cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None
    # Phase 2: locate the cycle entry
    entry = head
    while entry is not slow:
        entry = entry.next
        slow = slow.next
    return entry
```

![Figure 13](images/Two_Pointers_Complete_DSA_Guide/figure-13.png)

**Figure 13.** Cycle-entry proof: a is the prefix, b is the first arc, c is the remaining arc.

Let a = distance from head to entry, b = entry to meeting point, c = remaining distance, C = b+c. At the first meeting slow travels t and fast 2t. Their difference is kC, so 2t−t=kC and t=kC. Since t ≡ a+b (mod C), a+b ≡ 0 (mod C), hence a ≡ −b ≡ c (mod C). Moving a steps from head and a steps from the meeting point brings both to the entry.

##### 3.25 Other applications

Implicit sequences can also be traversed. In Find the Duplicate Number, under its particular constraints, `next_index = nums[current_index]` treats the array as an implicit linked structure.

**Practice:** 876 Middle of the Linked List (E); 141 Linked List Cycle (E); 202 Happy Number (E); 142 Linked List Cycle II (M); 287 Find the Duplicate Number (M); 143 Reorder List (M); 234 Palindrome Linked List (E).

#### Pattern 6 — Fixed gap (intermediate)

##### 3.26 Core intuition

Unlike fast/slow, both pointers move at the same speed after establishing a fixed separation. Find a position relative to the end without knowing the length.

![Figure 14](images/Two_Pointers_Complete_DSA_Guide/figure-14.png)

**Figure 14.** Both pointers advance together while their separation remains constant.

##### 3.27 Remove Nth Node From End of List (LC 19)

Brute force calculates length and traverses again. A fixed gap enables one coordinated traversal.

```python
def removeNthFromEnd(head, n):
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy
    # Establish a gap of n nodes
    for _ in range(n):
        fast = fast.next
    # Maintain the gap
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next
```

Assumes n is valid. For head `[1, 2, 3, 4, 5]` , n=2:

|**Stage**|**Slow**|**Fast**|
|---|---|---|
|Initialization|Dummy|Dummy|
|Establish gap|Dummy|2|
|Move both|1|3|
|Move both|2|4|
|Move both|3|5|

Slow precedes node 4; remove it to produce `[1, 2, 3, 5]` . A dummy simplifies head deletion. Time O(n), space O(1). Related: kth node from end, fixed-width ranges, fixed-distance comparisons.

#### Pattern 7 — Parallel traversal (beginner)

##### 3.28 Core intuition

Each pointer operates on a different sequence. Advance independently rather than restarting searches.

![Figure 15](images/Two_Pointers_Complete_DSA_Guide/figure-15.png)

**Figure 15.** Each pointer traverses its own sequence independently.

##### 3.29 Recognition signals

Merge sorted arrays, intersections, subsequences, compare strings, sorted intervals.

##### 3.30 Merge two sorted arrays

```python
def merge_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
```

`[1, 3, 5]` and `[2, 4, 6]` → `[1, 2, 3, 4, 5, 6]` . The smaller current element is the smallest remaining across both sequences. Time O(n+m), space O(n+m) for result and possible temporary slices.

##### 3.31 Backward merging (LC 88)

When nums1 has capacity for both arrays, merge from the end to avoid overwriting unread elements.

```python
def merge(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    write = m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1
```

Uses three indices but belongs to the pointer traversal family. Time O(n+m), space O(1).

##### 3.32 Subsequence matching (LC 392)

```python
def isSubsequence(s, t):
    i = j = 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1
    return i == len(s)
```

![Figure 16](images/Two_Pointers_Complete_DSA_Guide/figure-16.png)

**Figure 16.** The earliest matches for a, b and c in ahbgdc preserve their relative order.

Accept the earliest match, leaving the largest possible remainder of t. Time O(len(t)), space O(1).

##### 3.33 Intersection of sorted arrays

```python
def intersection(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return result
```

Preserves duplicate matches up to their minimum frequency across both arrays.

**Practice:** 88 Merge Sorted Array (E); 21 Merge Two Sorted Lists (E); 392 Is Subsequence (E); 350 Intersection of Two Arrays II (E); 844 Backspace String Compare (E); 986 Interval List Intersections (M).

#### Pattern 8 — Sliding window (intermediate)

##### 3.34 Core intuition

Pointers define the contiguous range `nums[left:right + 1]` . Maintain information about the entire window: sum, frequencies, distinct count, number of zeros, etc.

![Figure 17](images/Two_Pointers_Complete_DSA_Guide/figure-17.png)

**Figure 17.** Fixed-length windows move without changing size.

![Figure 18](images/Two_Pointers_Complete_DSA_Guide/figure-18.png)

**Figure 18.** Variable-length windows expand and contract according to validity.

##### 3.35 Fixed-size window: maximum sum of size K

|`def`|`max_sum_subarray(nums, k):`|
|---|---|
||`if not 1 <= k <= len(nums):`|
||`raise ValueError("Invalid window size")`|
||`window_sum = sum(nums[:k])`|
||`best = window_sum`|
||`for right in range(k, len(nums)):`|
||`window_sum += nums[right]`|
||`window_sum -= nums[right - k]`|
||`best = max(best, window_sum)`|
||`return best`|

New sum = old sum + incoming − outgoing. For `[2, 1, 5, 1, 3, 2]` , k=3:

|**Window**|**Sum**|
|---|---|
|[2, 1, 5]|8|
|[1, 5, 1]|7|
|[5, 1, 3]|9|
|[1, 3, 2]|6|

Answer 9. Brute force O(nk); sliding window O(n). The initial slice allocates O(k) space. Use `sum(nums[i] for i in range(k))` for strict O(1) auxiliary space.

##### 3.36 Variable window — longest valid range

```python
left = 0
best = 0
for right in range(len(nums)):
    # Add nums[right] to window state
    while window_is_invalid:
        # Remove nums[left] from window state
        left += 1
    best = max(best, right - left + 1)
```

Expand until invalid, shrink until valid, then update the answer.

###### Longest Substring Without Repeating Characters (LC 3)

```python
def lengthOfLongestSubstring(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best
```

![Figure 19](images/Two_Pointers_Complete_DSA_Guide/figure-19.png)

**Figure 19.** Longest unique substring walkthrough, steps 1–4 of 8.

![Figure 20](images/Two_Pointers_Complete_DSA_Guide/figure-20.png)

**Figure 20.** Longest unique substring walkthrough, steps 5–8 of 8.

Time O(n) expected; space O(min(n, character set size)).

##### 3.37 Variable window — shortest valid range

```python
left = 0
best = float("inf")
for right in range(len(nums)):
    # Add nums[right] to window state
    while window_is_valid:
        best = min(best, right - left + 1)
        # Remove nums[left] from window state
        left += 1
```

Expand until valid, then shrink as much as possible while recording valid candidates.

**Minimum Size Subarray Sum (LC 209)** — positive integers and positive target.

```python
def minSubArrayLen(target, nums):
    left = 0
    total = 0
    best = float("inf")
    for right in range(len(nums)):
        total += nums[right]
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best
```

`[2, 3, 1, 2, 4, 3]` , target=7 → 2, subarray `[4, 3]` .

**Amortized analysis:** right moves at most n times and left also moves at most n times across the execution. Total pointer movements ≤ 2n, so time O(n), not O(n²).

**Limitation: negative numbers.** With `[1, -1, 5]` and target 5, the standard algorithm can return 3 instead of 1. Removing 1 makes the sum too small before removing −1 would increase it. Monotonicity fails. Use prefix sums and a monotonic deque for arbitrary negative numbers (LC 862). Fixed-size windows can handle negatives because movement is independent of sum monotonicity.

##### 3.38 Sliding window decision table

|**Requirement**|**Strategy**|
|---|---|
|Exactly K elements|Fixed-size window|
|Longest valid substring|Shrink while invalid|
|Shortest valid substring|Shrink while valid|
|At most K distinct|Frequency map + variable window|
|No repeated elements|Hash set or last-seen map|
|Count subarrays with hereditary validity|Count valid suffixes|
|Maximum in each window|Monotonic deque|

**Practice:** 643 Maximum Average Subarray I (E); 3 Longest Substring Without Repeating Characters (M); 209 Minimum Size Subarray Sum (M); 424 Longest Repeating Character Replacement (M); 567 Permutation in String (M); 904 Fruit Into Baskets (M); 1004 Max Consecutive Ones III (M); 76 Minimum Window Substring (H); 239 Sliding Window Maximum (H).

#### Pattern 9 — Partitioning (intermediate)

##### 3.39 Core intuition

Rearrange elements into groups around a condition or pivot. Maintain clearly defined regions, rather than sorting everything at every step. Applications include odd/even, binary arrays, positive/negative, Quick Sort and Quick Select.

##### 3.40 Two-way partition: even before odd

```python
def partition(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        if nums[left] % 2 == 0:
            left += 1
        elif nums[right] % 2 != 0:
            right -= 1
        else:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
    return nums
```

![Figure 21](images/Two_Pointers_Complete_DSA_Guide/figure-21.png)

**Figure 21.** Two-way partition: the unprocessed region includes both boundary indices.

Invariant: before left all elements are even; after right all are odd. The middle is unknown. O(n) time, O(1) space; order within groups is not necessarily preserved.

##### 3.41 Three-way partition: Sort Colors (LC 75)

Dutch National Flag algorithm: sort 0, 1 and 2 in place. `low` is the next zero position, `mid` the current unprocessed element, `high` the last unprocessed position.

![Figure 22](images/Two_Pointers_Complete_DSA_Guide/figure-22.png)

**Figure 22.** Dutch national flag invariant: unknown elements occupy mid through high (inclusive).

```python
def sortColors(nums):
    low = mid = 0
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

![Figure 23](images/Two_Pointers_Complete_DSA_Guide/figure-23.png)

**Figure 23.** Sort Colors dry run, states 1–4 of 7.

![Figure 24](images/Two_Pointers_Complete_DSA_Guide/figure-24.png)

**Figure 24.** Sort Colors dry run, states 5–7 of 7.

Do not increment mid after swapping with high: the incoming element is unprocessed and could be 0, 1 or 2. When swapping with low, the incoming value is already known to be 1 if low < mid, otherwise it is the same element. Every iteration reduces the unknown region by one. O(n) time, O(1) space.

**Practice:** 905 Sort Array By Parity (E); 283 Move Zeroes (E); 75 Sort Colors (M); 215 Kth Largest Element in an Array (M).

#### Pattern 10 — K-Sum reduction (intermediate to advanced)

##### 3.42 Core intuition

Fix some elements and reduce the remaining problem to sorted Two Sum.

![Figure 25](images/Two_Pointers_Complete_DSA_Guide/figure-25.png)

**Figure 25.** K-Sum recursively fixes elements until the remaining search is a sorted Two Sum.

##### 3.43 3Sum (LC 15)

Find all unique triplets whose sum is zero. Fix a in a+b+c=0, then solve b+c=−a.

```python
def threeSum(nums):
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if nums[i] > 0:
            break
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
    return result
```

Input `[-1, 0, 1, 2, -1, -4]` becomes `[-4, -1, -1, 0, 1, 2]` .

![Figure 26](images/Two_Pointers_Complete_DSA_Guide/figure-26.png)

**Figure 26.** Two unique triplets are found while the first value stays fixed.

Output `[[-1, -1, 2], [-1, 0, 1]]` . Sorting gives monotonic movement, adjacent duplicates and pruning opportunities. O(n log n) sorting + O(n²) search = O(n²) overall. O(1) search auxiliary space excluding output; Python sorting may use O(n) extra space.

##### 3.44 Generalization to K-Sum

|**Problem**|**Brute force**|**Sorted search**|
|---|---|---|
|2Sum|O(n²)|O(n)|
|3Sum|O(n³)|O(n²)|
|4Sum|O(n⁴)|O(n³)|
|K-Sum (fixed k)|O(nᵏ)|O(nᵏ⁻¹)|

```python
def k_sum(nums, target, k):
    nums.sort()
    n = len(nums)
    def solve(start, target, k):
        result = []
        if n - start < k:
            return result
        if k == 2:
            left, right = start, n - 1
            while left < right:
                total = nums[left] + nums[right]
                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    result.append([nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
            return result
        # Reduce K-Sum to (K-1)-Sum
        for i in range(start, n - k + 1):
            if i > start and nums[i] == nums[i - 1]:
                continue
            for subset in solve(i + 1, target - nums[i], k - 1):
                result.append([nums[i]] + subset)
        return result
    if k < 2:
        raise ValueError("k must be at least 2")
    return solve(0, target, k)
```

Reusable for unique value combinations. Not optimal for every K-Sum variant: hash-based meet-in-themiddle may be preferable for decision or counting problems.

**Practice:** 15 3Sum (M); 16 3Sum Closest (M); 18 4Sum (M); 259 3Sum Smaller (M).

#### Pattern 11 — Pair and range counting (advanced)

##### 3.45 Core intuition

Count whole groups of valid combinations rather than enumerating them individually. Exploit sorted order or hereditary window validity.

##### 3.46 Count pairs with sum smaller than target

For sorted nums, count indices i<j with nums[i]+nums[j]<target. If nums[left]+nums[right]<target, every partner from left+1 to right works with left. Add right−left.

![Figure 27](images/Two_Pointers_Complete_DSA_Guide/figure-27.png)

**Figure 27.** Target = 7: all four pairs involving 1 have sum less than 7.

```python
def count_pairs(nums, target):
    nums.sort()
    left, right = 0, len(nums) - 1
    count = 0
    while left < right:
        if nums[left] + nums[right] < target:
            count += right - left
            left += 1
        else:
            right -= 1
    return count
```

O(n log n) including sorting, O(n) if already sorted and sorting is omitted. Counting pairs one by one would recreate unnecessary brute-force work.

##### 3.47 Count subarrays with at most K distinct values

If every suffix of a valid window `[left, right]` is valid, there are right−left+1 valid subarrays ending at right.

![Figure 28](images/Two_Pointers_Complete_DSA_Guide/figure-28.png)

**Figure 28.** All four suffixes of this at-most-two-distinct window are valid.

```python
from collections import defaultdict
def at_most_k(nums, k):
    if k < 0:
        return 0
    freq = defaultdict(int)
    left = count = 0
    for right in range(len(nums)):
        freq[nums[right]] += 1
        while len(freq) > k:
            freq[nums[left]] -= 1
            if freq[nums[left]] == 0:
                del freq[nums[left]]
            left += 1
        count += right - left + 1
    return count
```

O(n) expected time, O(min(n, k+1)) auxiliary space for nonnegative k.

##### 3.48 Exactly K using At Most K (LC 992)

A window with exactly K distinct values may become invalid after shrinking. Instead subtract the number with at most K−1 from the number with at most K.

###### Exactly(K) = AtMost(K) − AtMost(K−1)

![Figure 29](images/Two_Pointers_Complete_DSA_Guide/figure-29.png)

**Figure 29.** Exactly K is the set difference between at most K and at most K−1.

```python
def subarraysWithKDistinct(nums, k):
    return at_most_k(nums, k) - at_most_k(nums, k - 1)
```

For `[1, 2, 1, 2, 3]` , k=2: at most 2 = 12, at most 1 = 5, exactly 2 = 7. The counting identity is separate from whether a sliding window can calculate its terms; monotonic validity is still needed.

**Practice:** 2824 Count Pairs Whose Sum is Less than Target (E); 259 3Sum Smaller (M); 930 Binary Subarrays With Sum (M); 1248 Count Number of Nice Subarrays (M); 713 Subarray Product Less Than K (M); 992 Subarrays with K Different Integers (H).

## 4. Additional important subpatterns

#### 4.1 Expand around the center (LC 5)

Longest Palindromic Substring: move away from a common center instead of inward.

![Figure 30](images/Two_Pointers_Complete_DSA_Guide/figure-30.png)

**Figure 30.** Center expansion finds mirrored characters around an odd or even center.

```python
def longestPalindrome(s):
    start = end = 0
    def expand(left, right):
        while (left >= 0 and right < len(s)
               and s[left] == s[right]):
            left -= 1
            right += 1
        return left + 1, right - 1
    for i in range(len(s)):
        # Odd-length palindrome
        l1, r1 = expand(i, i)
        # Even-length palindrome
        l2, r2 = expand(i, i + 1)
        if r1 - l1 > end - start:
            start, end = l1, r1
        if r2 - l2 > end - start:
            start, end = l2, r2
    return s[start:end + 1]
```

There are 2n−1 nonempty centers for a nonempty string. Each expansion costs O(n). Total O(n²) time, O(1) auxiliary space excluding the returned substring. Manacher's algorithm solves this in linear time.

#### 4.2 Same-direction pair search

Find two elements with difference k, where k≥0.

```python
def find_pair_difference(nums, k):
    if k < 0:
        return False
    nums.sort()
    left, right = 0, 1
    while right < len(nums):
        if left == right:
            right += 1
            continue
        diff = nums[right] - nums[left]
        if diff == k:
            return True
        elif diff < k:
            right += 1
        else:
            left += 1
    return False
```

Increasing right increases or maintains the difference; increasing left decreases or maintains it. O(n) search after sorting.

#### 4.3 Head-switching pointers (LC 160)

Intersection of Two Linked Lists: start at different heads; upon reaching the end, switch to the other list's head.

```python
def getIntersectionNode(headA, headB):
    a, b = headA, headB
    while a is not b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a
```

![Figure 31](images/Two_Pointers_Complete_DSA_Guide/figure-31.png)

**Figure 31.** Two acyclic lists may share a suffix; switching heads aligns their traversals.

Each pointer travels both unique prefixes before reaching the intersection. If the unique prefixes have lengths a and b and shared suffix c, the traversals align because a+c+b = b+c+a. Both meet at the shared node or both reach None. O(n+m) time, O(1) space.

## 5. Recognize Two Pointers in unfamiliar problems

#### 5.1 Pattern recognition decision tree

![Figure 32](images/Two_Pointers_Complete_DSA_Guide/figure-32.png)

**Figure 32.** Pattern recognition map: match the problem relationship to a candidate technique.

#### 5.2 Questions to ask

   - Can I represent the search state using two positions?

1.

   - What information does each pointer represent?

2.

   - Can I discard a candidate or finalize a position without missing a solution?

3.

   - Does pointer movement change the condition predictably?

4.

   - Can pointers move monotonically without revisiting previous states?

5.

6. Can I maintain an invariant?

If these have convincing answers, Two Pointers is a strong candidate.

## 6. Derive an optimal solution independently

#### Step 1 — Start with brute force

Understand all combinations that brute force explores.

```python
for i in range(n):
    for j in range(i + 1, n):
        check(nums[i], nums[j])
```

#### Step 2 — Identify redundant work

Can checking one pair reveal information about other pairs? In sorted Two Sum one comparison can eliminate all remaining pairs involving one boundary.

#### Step 3 — Find a useful property

Sorted order, symmetry, monotonicity, relative distance, processed elements or window validity. Without one, moving pointers may be unjustified.

#### Step 4 — Define pointer meanings

|**Pointer**|**Meaning**|
|---|---|
|left|Smallest remaining candidate or range start|
|right|Largest remaining candidate or range end|
|read|Current unprocessed element|
|write|Next available output position|
|slow|Slower traversal or reference position|
|fast|Faster traversal or leading position|

#### Step 5 — Establish an invariant

An invariant remains true before and after each iteration.

|**Pattern**|**Invariant**|
|---|---|
|Sorted Two Sum|Every not-yet-eliminated valid pair lies in the search range|
|Palindrome|All processed mirrored characters match|
|Read and write|Output prefix contains correct accepted elements|
|Fixed gap|Pointers remain K positions apart|
|Sliding window|After restoring validity the window is valid|
|Partitioning|Processed regions satisfy their conditions|

#### Step 6 — Prove pointer movement

For each move, ask: **Why is it safe to ignore the candidates I am discarding?** If this cannot be explained, the solution may be a heuristic rather than a correct optimization.

#### Step 7 — Prove termination and analyze complexity

For inward movement, D = right−left decreases each iteration by at least one until the loop ends. For samedirection movement, bound the total forward moves. Account for sorting, state operations, recursion, output construction and preprocessing.

## 7. Common mistakes and pitfalls

|**Mistake**|**Correct approach**|
|---|---|
|Sorted pair logic on unsorted data|Sort or use hashing|
|Sorting when original indices needed|Preserve indices or hash|
|`left <= right`for distinct pairs|Usually`left < right`|
|`left < right`when all elements must be processed|Consider`left <= right`|
|Forgetting pointer movement|Ensure progress or termination|
|Moving both without justification|Discard only a safely eliminable boundary|
|Duplicate handling missing in 3Sum|Skip repeated fixed and matched values|
|Increment mid after swap with high|Re-examine incoming element|
|Access fast.next.next without checking|Use`while fast and fast.next`|
|Sum-based window with arbitrary negatives|Check monotonicity|
|Nested loops assumed O(n²)|Count total pointer moves|
|Ignoring Python slice allocation|Avoid slices for strict O(1) space|
|Claiming O(n) after sorting|Include O(n log n) preprocessing|
|Comparing node values, not identity|Use`is`for shared nodes|

#### 7.1 Loop boundaries

|`while left < right:`|`# Two distinct positions`|
|---|---|
|`while left <= right:`|`# Process final remaining position`|
|`while fast and fast.next:`|`# Advance two linked-list steps safely`|

The first suits pair search or mirrored swaps; the second suits three-way partitioning and some rainwater implementations; the third suits fast/slow linked lists.

#### 7.2 Edge cases to test

![Figure 33](images/Two_Pointers_Complete_DSA_Guide/figure-33.png)

**Figure 33.** Printable progress tracker, shown at its initial state.

- □ Empty input

- □ Single element

- □ Two elements

- All elements equal

-

- Many duplicate elements

-

- Already sorted input

-

- Reverse-sorted input

-

- Negative numbers or zeroes

-

- No valid answer

-

- Multiple valid answers

-

- Answer at the first or last position

-

- Linked-list cycle starting at head

-

Use the cases relevant to the input constraints.

## 8. Two Pointers vs. other DSA techniques

#### 8.1 Two Pointers vs. hashing (Two Sum)

|**Feature**|**Two Pointers**|**Hashing**|
|---|---|---|
|Requires sorted input|Usually for pair sum|No|
|Search time|O(n)|O(n) expected|
|Auxiliary space|O(1)|O(n)|
|Original indices|Care needed if sorting|Yes|
|Unique value combinations|Convenient after sorting|Additional handling|

Choose Two Pointers when sorted order is available or sorting is acceptable and memory efficiency matters. Choose hashing when unsorted input and original indices are required.

#### 8.2 Two Pointers vs. sliding window

|**Two Pointers**|**Sliding Window**|
|---|---|
|General traversal|Specialized range technique|
|Can move in opposite directions|Usually forward|
|Can inspect just boundaries|Maintains state across range|
|Pairs, linked lists, partitions|Contiguous subarrays or substrings|
|Frequently O(1) space|May require set, map or deque|

Sliding Window is a subcategory of Two Pointers, but not every Two Pointers algorithm is a sliding window.

#### 8.3 Two Pointers vs. binary search

|**Two Pointers**|**Binary Search**|
|---|---|
|Coordinated positions|Repeatedly divides search space|
|Commonly O(n)|Commonly O(log n) per search|
|Pairs and ranges|Monotonic spaces|
|Moves boundaries incrementally|Jumps to middle|

Binary search per element for sorted pair search takes O(n log n); Two Pointers takes O(n). For a single sorted element, binary search is preferable.

## 9. Pattern-based practice roadmap

Follow the levels rather than solving random problems. E = Easy, M = Medium, H = Hard. Problem IDs refer to LeetCode.

![Figure 34](images/Two_Pointers_Complete_DSA_Guide/figure-34.png)

**Figure 34.** Printable progress tracker, shown at its initial state.

#### Level 1 — Fundamentals (5)

Understand movement and termination.

- 344 Reverse String (E)

-

- 125 Valid Palindrome (E)

-

- 167 Two Sum II (M)

-

- 977 Squares of a Sorted Array (E)

-

- □ 392 Is Subsequence (E)

#### Level 2 — In-place modifications (6)

Develop read/write invariants and partitioning.

- 27 Remove Element (E)

-

- 26 Remove Duplicates from Sorted Array (E)

-

- 283 Move Zeroes (E)

-

- 88 Merge Sorted Array (E)

-

- 80 Remove Duplicates from Sorted Array II (M)

-

- □ 75 Sort Colors (M)

#### Level 3 — Linked lists (6)

Understand relative positions and cycle detection.

- □ 876 Middle of the Linked List (E)

- □ 141 Linked List Cycle (E)

- 160 Intersection of Two Linked Lists (E)

-

- 19 Remove Nth Node From End of List (M)

-

- 142 Linked List Cycle II (M)

-

- 287 Find the Duplicate Number (M)

-

#### Level 4 — Greedy and K-Sum (6)

Prove safe elimination and reduction.

- 11 Container With Most Water (M)

-

- □ 881 Boats to Save People (M)

- 15 3Sum (M)

-

- 16 3Sum Closest (M)

-

- 18 4Sum (M)

-

- □ 42 Trapping Rain Water (H)

#### Level 5 — Sliding window (6)

Maintain state and validity.

- 643 Maximum Average Subarray I (E)

-

- 3 Longest Substring Without Repeating Characters (M)

-

- 209 Minimum Size Subarray Sum (M)

-

- 904 Fruit Into Baskets (M)

-

- 1004 Max Consecutive Ones III (M)

-

- □ 76 Minimum Window Substring (H)

#### Level 6 — Advanced counting (5)

Count groups and derive mathematical transformations.

- 2824 Count Pairs Whose Sum is Less than Target (E)

-

- 713 Subarray Product Less Than K (M)

-

- 930 Binary Subarrays With Sum (M)

-

- 1248 Count Number of Nice Subarrays (M)

-

- 992 Subarrays with K Different Integers (H)

-

**Learning method:** derive brute force, identify redundant work, establish pointer meanings, prove the movement, implement and test. Mastery means being able to explain correctness without looking at the code.

## 10. Test your pattern recognition

Choose the best option before consulting the answer key. Score: ____ / 10.

###### 1. A sorted array contains two numbers whose sum equals a target. Which pattern?

A. Fast and Slow · B. Opposite Direction · C. Sliding Window · D. Partitioning

###### 2. Remove all occurrences of a value in place, preserving the other elements' order.

A. Read and Write · B. Fixed Gap · C. Fast and Slow · D. K-Sum

###### 3. Detect a linked-list cycle using constant extra space.

A. Parallel Traversal · B. Sliding Window · C. Fast and Slow · D. Symmetric Traversal

**4. Longest contiguous substring with at most two distinct characters.**

A. K-Sum · B. Partitioning · C. Opposite Direction · D. Variable Sliding Window

**5. Find the fourth node from the end of a singly linked list.**

A. Fixed Gap · B. Fast and Slow · C. Greedy Two Pointers · D. Read and Write

**6. Find all unique triplets whose sum equals zero.**

A. Symmetric Traversal · B. K-Sum Reduction · C. Fixed Window · D. Fast and Slow

**7. Maximum water container formed by two vertical lines.**

A. Read and Write · B. Parallel Traversal · C. Greedy Two Pointers · D. Fixed Gap

**8. Shortest subarray sum at least K, with arbitrary negative numbers allowed.**

A. Standard Variable Sliding Window · B. Opposite Direction · C. Read and Write · D. Prefix Sum + Monotonic Deque

###### 9. Count pairs with a sum less than target in a sorted array.

A. Pair Counting · B. Fast and Slow · C. Fixed Gap · D. Center Expansion

###### 10. Longest palindromic substring by examining each possible center.

A. Read and Write · B. Center Expansion · C. Parallel Traversal · D. K-Sum

#### Answer key and explanations

|**#**|**Answer**|**Why**|
|---|---|---|
|1|B|Sorted order lets you discard a boundary based on the sum.|
|2|A|Read examines; write compacts accepted values.|
|3|C|Different speeds guarantee a meeting in a cycle.|
|4|D|Maintain frequencies; shrink beyond two distinct characters.|
|5|A|Establish a gap of four nodes and move together.|
|6|B|Sort, fix one value, solve Two Sum.|
|7|C|Keeping the shorter boundary and reducing width cannot improve area.|
|8|D|Negatives break standard window sum monotonicity.|
|9|A|One valid pair guarantees right−left valid partners.|
|10|B|Expand from odd or even centers while characters match.|

## 11. Quick revision cheat sheet

#### 11.1 Master pattern table

|**Pattern**|**Initialization**|**Movement**|
|---|---|---|
|Opposite direction|left=0, right=n−1|Target comparison|
|Symmetric traversal|left=0, right=n−1|Both inward|
|Greedy|Opposite boundaries|Discard inferior boundary|
|Read and write|read=0, write=0|Read always, write conditionally|
|Fast and slow|slow=fast=head|One step vs. two|
|Fixed gap|Establish K-step gap|Both one step|
|Parallel traversal|i=0, j=0|Advance by comparison|
|Fixed window|Length K|Add incoming, remove outgoing|
|Longest variable window|left=0|Expand; shrink while invalid|
|Shortest variable window|left=0|Expand; shrink while valid|
|Partitioning|Region boundaries|Swap and update|
|K-Sum|Sort and fix elements|Reduce to Two Sum|
|Counting|Sorted range or valid window|Count entire groups|
|Center expansion|Common center|Move outward|

#### 11.2 Complexity cheat sheet

![Figure 35](images/Two_Pointers_Complete_DSA_Guide/figure-35.png)

**Figure 35.** Illustrative growth of linear, n log n, and quadratic work on a common linear scale.

|**Technique**|**Typical time**|**Auxiliary space**|
|---|---|---|
|Standard Two Pointers|O(n)|O(1)|
|Sorting + Two Pointers|O(n log n)|Sorting-dependent|
|Fast and slow|O(n)|O(1)|
|Parallel traversal|O(n+m)|O(1), excluding output (avoid slices)|
|Sliding window|O(n)|O(1) to O(n), depending on state|
|Three-way partition|O(n)|O(1)|
|3Sum|O(n²)|Sorting-dependent, excluding output|
|4Sum|O(n³)|Sorting-dependent, excluding output|
|Center expansion|O(n²)|O(1), excluding output|

#### 11.3 Essential formulas

|**Application**|**Formula**|
|---|---|
|Window length|`right - left + 1`|
|Pointer distance|`right - left`|
|Symmetric index|`n - 1 - i`|
|Valid sorted pairs with fixed left|`right - left`|
|Valid suffix subarrays|`right - left + 1`|
|Exactly K|`at_most(k) - at_most(k - 1)`|
|Container area|`min(height[left], height[right]) * (right - left)`|
|Trapped water|`min(left_max, right_max) - height[i]`|

## 12. Final mental model

![Figure 36](images/Two_Pointers_Complete_DSA_Guide/figure-36.png)

**Figure 36.** Five principles connect the major Two Pointers patterns.

|**Principle**|**Examples**|
|---|---|
|Eliminate|Two Sum, Container With Most Water|
|Compare|Palindrome, Subsequence, Merge|
|Maintain|Sliding Window, Fixed Gap, Fast and Slow|
|Partition|Move Zeroes, Remove Duplicates, Sort Colors|
|Count|Pair Counting, Exactly K Distinct|

#### Mastery checklist

Distinguish major patterns, derive correct pointer movement, formulate an invariant, prove no necessary candidate is skipped, recognize failures of monotonicity, and analyze the complete time and space complexity.

This is a learning-oriented classification, not an official universal taxonomy. Problems can belong to multiple patterns. Sliding Window and three-way partitioning are included because their reasoning is closely related.

**The golden rule:** Don't move a pointer simply because a condition is true. Move it because you can prove that the movement preserves correctness and eliminates unnecessary work.

Once you understand this principle, unfamiliar problems become easier to derive rather than memorize.
