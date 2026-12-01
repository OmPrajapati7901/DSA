##### PATTERN-BASED LEARNING GUIDE

# Sliding Window Technique in Python

Eight reusable patterns, worked examples, visual traces, complexity analysis and interview revision.

From fixed-size windows to frequency matching, exact-K counting and monotonic deques.

### Contents

|1. Foundations<br>............................................................|.......<br>2|11. Data structures and complexity<br>............................<br>24|
|---|---|---|
|2. Pattern 1 — Fixed-size Sliding Window<br>............|.......<br>4|12. When not to use Sliding Window<br>........................<br>25|
|3. Pattern 2 — Longest Valid Window<br>...................<br>4. Pattern 3 — Shortest Valid Window<br>..................|.......<br>6<br>.......<br>9|13. Sliding Window vs. Two Pointers vs. Prefix Sum<br>.............................................................................................<br>26|
|5. Pattern 4 — Frequency Matching Window<br>......|.....<br>11|14. Common mistakes<br>....................................................<br>27|
|6. Pattern 5 — Minimum Covering Window<br>........|.....<br>13|15. Master Sliding Window cheat sheet<br>....................<br>29|
|7. Pattern 6 — Counting Valid Subarrays<br>..............|.....<br>16|16. Recommended practice roadmap<br>.........................<br>31|
|8. Pattern 7 — Exactly K Sliding Window<br>.............|.....<br>18|17. Pattern recognition quiz<br>.........................................<br>32|
|9. Pattern 8 — Monotonic Deque<br>...........................|.....<br>20|18. Interview problem-solving framework<br>................<br>33|
|10. Pattern recognition decision tree<br>....................|.....<br>23|19. Final revision notes<br>..................................................<br>34|

## 1. Foundations

### What is Sliding Window?

Sliding Window efficiently processes contiguous portions of an array or string without recalculating overlapping information. Maintain `left` and `right` as inclusive endpoints, a window state (sum, frequency, count, product, or other property), and a result.

##### Window length = right − left + 1.

![Figure 1](images/Sliding_Window_Python/figure-01.png)

**Figure 1.** All four positions of the size-three window. Only one element enters and one leaves at each move.

When a window moves, reuse the calculation: **new sum = old sum − outgoing element + incoming element.**

### Why use Sliding Window?

Find the maximum sum of any contiguous subarray of size `k` . For `nums = [2, 1, 5, 1, 3, 2]` , `k = 3` , the answer is 9.

#### Brute force

```python
def max_sum(nums, k):
    result = float('-inf')
    for i in range(len(nums) - k + 1):
        current_sum = sum(nums[i:i + k])
        result = max(result, current_sum)
    return result
```

Time O(n × k); auxiliary space O(k) due to slicing.

#### Sliding Window

```python
def max_sum(nums, k):
    window_sum = 0
    result = float('-inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        if right >= k:
            window_sum -= nums[right - k]
        if right >= k - 1:
            result = max(result, window_sum)
    return result
```

Time O(n); auxiliary space O(1).

![Figure 2](images/Sliding_Window_Python/figure-02.png)

**Figure 2.** Approximate elements processed: brute force k(n-k+1) versus n incremental steps (constant factors omitted).

### Recognizing Sliding Window problems

|**Problem keyword**|**Possible pattern**|
|---|---|
|Contiguous subarray / substring|Sliding Window|
|Subarray of size k / maximum average|Fixed-size window|
|Longest substring|Variable-size window|
|Shortest subarray|Variable-size window|
|At most k distinct elements|Variable-size window|
|Exactly k distinct elements|Counting windows|
|Contains all characters|Minimum covering window|
|Permutation of a string|Frequency-based window|
|Maximum in every window|Monotonic deque|
|Median in every window|Two heaps / ordered structure|

Ask three questions: Are the elements contiguous? Can the state be updated efficiently when adding or removing an element? Can validity be determined, and does it support one-directional pointer movement? Negative numbers can break the monotonic behavior required by variable sum-based windows.

### Pattern classification

![Figure 3](images/Sliding_Window_Python/figure-03.png)

**Figure 3.** The two main window families and their common subpatterns.

|**Pattern**|**Purpose**|
|---|---|
|1. Fixed-size|Process exactly k elements|
|2. Longest valid|Maximize length under a constraint|
|3. Shortest valid|Minimize length under a constraint|
|4. Frequency matching|Find anagrams and permutations|
|5. Minimum covering|Cover all required elements|
|6. Count valid|Count windows satisfying a condition|
|7. Exactly K|Convert exact to at-most constraints|
|8. Monotonic deque|Maintain maximum or minimum efficiently|

## 2. Pattern 1 — Fixed-size Sliding Window

**Beginner.** Use when the problem specifies the size of the subarray or substring: maximum/minimum sum, average, vowels, or distinct elements in a window of size k.

### Core idea

Expand until the size becomes k. Every subsequent incoming element displaces the oldest element.

![Figure 4](images/Sliding_Window_Python/figure-04.png)

**Figure 4.** A fixed-size window advances without changing its length.

### General template

```python
left = 0
window_state = 0
result = float('-inf')
for right in range(len(nums)):
    # Add incoming element
    window_state += nums[right]
    # Remove outgoing element if oversized
    if right - left + 1 > k:
        window_state -= nums[left]
        left += 1
    # Process complete window
    if right - left + 1 == k:
        result = max(result, window_state)
return result
```

Adapt state and result to the problem. Templates are function-body snippets.

### Example — Maximum Average Subarray I (643)

Find the maximum average of any contiguous subarray of length k. `nums = [1, 12, -5, -6, 50, 3]` , `k = 4` . Expected: `12.75` .

```python
def findMaxAverage(nums, k):
    left = 0
    window_sum = 0
    max_sum = float('-inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        if right - left + 1 > k:
            window_sum -= nums[left]
            left += 1
        if right - left + 1 == k:
            max_sum = max(max_sum, window_sum)
    return max_sum / k
```

|**Right**|**Window**|**Sum**|**Max sum**|
|---|---|---|---|
|0|[1]|1|—|
|1|[1,12]|13|—|
|2|[1,12,-5]|8|—|

|**Right**|**Window**|**Sum**|**Max sum**|
|---|---|---|---|
|3|[1,12,-5,-6]|2|2|
|4|[12,-5,-6,50]|51|51|
|5|[-5,-6,50,3]|42|51|

Maximum average = 51 / 4 = 12.75. Time O(n); space O(1).

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|643|Maximum Average Subarray I|Easy|
|1343|Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold|Medium|
|1456|Maximum Number of Vowels in a Substring of Given Length|Medium|
|2461|Maximum Sum of Distinct Subarrays With Length K|Medium|
|1052|Grumpy Bookstore Owner|Medium|

**Remember:** Add → remove if oversized → process when size equals K.

## 3. Pattern 2 — Longest Valid Window

**Intermediate.** Maximize a contiguous range under a constraint: no repeated characters, at most k distinct elements, at most k zeros, or nonnegative sum at most a target.

### Core idea

Expand with right. When invalid, shrink from the left until valid again.

![Figure 5](images/Sliding_Window_Python/figure-05.png)

**Figure 5.** A repeated character forces the left endpoint forward until uniqueness is restored.

### General template

```python
left = 0
max_length = 0
for right in range(len(nums)):
    add(nums[right])
    while window_is_invalid():
        remove(nums[left])
        left += 1
    max_length = max(max_length, right - left + 1)
return max_length
```

The functions `add` , `remove` , and `window_is_invalid` are placeholders.

### Example — Longest Substring Without Repeating Characters (3)

Find the longest substring without repeated characters. `s = "abcabcbb"` → `3` .

```python
def lengthOfLongestSubstring(s):
    left = 0
    seen = set()
    max_length = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length
```

![Figure 6](images/Sliding_Window_Python/figure-06.png)

**Figure 6.** All eight steps of the unique-substring dry run; the best length remains three.

#### Optimized last-seen indices

```python
def lengthOfLongestSubstring(s):
    last_seen = {}
    left = 0
    max_length = 0
    for right, char in enumerate(s):
        if char in last_seen:
            left = max(left, last_seen[char] + 1)
        last_seen[char] = right
        max_length = max(max_length, right - left + 1)
    return max_length
```

Use `max(left, last_seen[char] + 1)` because a previous occurrence may already be outside the window. Never move left backward. Time O(n) expected; space O(min(n, alphabet size)).

### Variation — At most K distinct elements

Fruit Into Baskets (904): longest subarray with at most two distinct elements.

```python
from collections import defaultdict
def totalFruit(fruits):
    left = 0
    freq = defaultdict(int)
    max_length = 0
    for right, fruit in enumerate(fruits):
        freq[fruit] += 1
        while len(freq) > 2:
            freq[fruits[left]] -= 1
            if freq[fruits[left]] == 0:
                del freq[fruits[left]]
            left += 1
        max_length = max(max_length, right - left + 1)
    return max_length
```

Delete zero-frequency keys so `len(freq)` represents distinct elements in the window.

### Variation — At most K violations

Max Consecutive Ones III (1004): longest sequence of ones after flipping at most k zeros.

```python
def longestOnes(nums, k):
    left = 0
    zeros = 0
    max_length = 0
    for right, num in enumerate(nums):
        if num == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        max_length = max(max_length, right - left + 1)
    return max_length
```

The window is valid when the number of zeros ≤ k.

### Advanced variation — Character replacement (424)

Longest Repeating Character Replacement: longest substring convertible to a repeated character using at most k replacements. **Replacements needed = window length − highest frequency.**

```python
from collections import defaultdict
def characterReplacement(s, k):
    freq = defaultdict(int)
    left = 0
    max_freq = 0
    result = 0
    for right, char in enumerate(s):
        freq[char] += 1
        max_freq = max(max_freq, freq[char])
        while right - left + 1 - max_freq > k:
            freq[s[left]] -= 1
            left += 1
        result = max(result, right - left + 1)
    return result
```

`max_freq` is intentionally not decreased while shrinking. This preserves the correct maximum length, though the current window may not be strictly valid. Do not blindly use the optimization to return an actual valid substring.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|3|Longest Substring Without Repeating Characters|Medium|
|904|Fruit Into Baskets|Medium|
|1004|Max Consecutive Ones III|Medium|
|424|Longest Repeating Character Replacement|Medium|
|1493|Longest Subarray of 1's After Deleting One Element|Medium|
|340|Longest Substring with At Most K Distinct Characters|Medium|
|1208|Get Equal Substrings Within Budget|Medium|
|2024|Maximize the Confusion of an Exam|Medium|

**Remember:** Expand → shrink while invalid → maximize.

## 4. Pattern 3 — Shortest Valid Window

**Intermediate.** Find the minimum length satisfying a condition. Shrink while valid rather than while invalid. Expand until satisfied, then shrink to find the shortest answer.

![Figure 7](images/Sliding_Window_Python/figure-07.png)

**Figure 7.** For target 7, shrinking valid windows eventually finds [4, 3].

### General template

```python
left = 0
min_length = float('inf')
for right in range(len(nums)):
    add(nums[right])
    while window_is_valid():
        min_length = min(min_length, right - left + 1)
        remove(nums[left])
        left += 1
return 0 if min_length == float('inf') else min_length
```

### Example — Minimum Size Subarray Sum (209)

Given positive integers, find the shortest subarray whose sum is at least `target` . `nums = [2, 3, 1, 2, 4, 3]` , `target = 7` → `2` ( `[4, 3]` ).

```python
def minSubArrayLen(target, nums):
    left = 0
    window_sum = 0
    min_length = float('inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        while window_sum >= target:
            min_length = min(min_length, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return 0 if min_length == float('inf') else min_length
```

|**Right**|**Valid windows found**|**Minimum length**|
|---|---|---|
|0–2|None|∞|
|3|[2,3,1,2]|4|
|4|[3,1,2,4], [1,2,4]|3|
|5|[2,4,3], [4,3]|2|

Time O(n); space O(1). Positive integers matter: adding increases the sum; removing decreases it. With negative integers, use prefix sums and a monotonic deque for the corresponding shortest-subarray problem.

### Longest versus shortest

|**Property**|**Longest valid**|**Shortest valid**|
|---|---|---|
|Goal|Maximum length|Minimum length|
|Shrink|While invalid|While valid|
|Update result|After shrinking|Before removing|
|Initial result|0|float('inf')|
|Operation|max()|min()|

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|209|Minimum Size Subarray Sum|Medium|
|1234|Replace the Substring for Balanced String|Medium|
|76|Minimum Window Substring|Hard|
|1574|Shortest Subarray to be Removed to Make Array Sorted|Medium; related two pointers|

**Remember:** Expand → shrink while valid → minimize before removing.

## 5. Pattern 4 — Frequency Matching Window

**Intermediate.** Find substrings with exactly the same characters and frequencies as another string (anagrams, permutations). Maintain `need = Counter(pattern)` and `window = Counter()` with size `len(pattern)` ; a match occurs when `window == need` .

![Figure 8](images/Sliding_Window_Python/figure-08.png)

**Figure 8.** Each required character has the same frequency in both strings, so the window is an anagram.

### General template

```python
from collections import Counter
need = Counter(pattern)
window = Counter()
left = 0
k = len(pattern)
result = []
for right, char in enumerate(s):
    window[char] += 1
    if right - left + 1 > k:
        window[s[left]] -= 1
        if window[s[left]] == 0:
            del window[s[left]]
        left += 1
    if right - left + 1 == k:
        if window == need:
            result.append(left)
return result
```

### Example — Find All Anagrams in a String (438)

Return starting indices of substrings in `s` that are anagrams of `p` . `s = "cbaebabacd"` , `p = "abc"` → `[0, 6]` .

![Figure 9](images/Sliding_Window_Python/figure-09.png)

**Figure 9.** Matching substrings start at indices 0 and 6.

```python
from collections import Counter
def findAnagrams(s, p):
    need = Counter(p)
    window = Counter()
    left = 0
    k = len(p)
    result = []
    for right, char in enumerate(s):
        window[char] += 1
        if right - left + 1 > k:
            window[s[left]] -= 1
            if window[s[left]] == 0:
                del window[s[left]]
            left += 1
        if right - left + 1 == k and window == need:
            result.append(left)
    return result
```

For alphabet size A, time O(n × A + m) and auxiliary space O(A), excluding output. For lowercase English letters, A = 26, so time O(n + m).

### Optimized frequency matching

Instead of comparing the entire map, track how many distinct required frequencies exactly match.

```python
from collections import Counter, defaultdict
def findAnagrams(s, p):
    need = Counter(p)
    window = defaultdict(int)
    left = 0
    matched = 0
    required = len(need)
    k = len(p)
    result = []
    for right, char in enumerate(s):
        if char in need:
            window[char] += 1
            if window[char] == need[char]:
                matched += 1
            elif window[char] == need[char] + 1:
                matched -= 1
        if right - left + 1 > k:
            outgoing = s[left]
            if outgoing in need:
                if window[outgoing] == need[outgoing]:
                    matched -= 1
                elif window[outgoing] == need[outgoing] + 1:
                    matched += 1
                window[outgoing] -= 1
            left += 1
        if right - left + 1 == k and matched == required:
            result.append(left)
    return result
```

Expected O(n + m) time; O(distinct characters in p) auxiliary space. For a fixed small alphabet, the simple Counter version is often preferable.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|567|Permutation in String|Medium|
|438|Find All Anagrams in a String|Medium|
|1876|Substrings of Size Three with Distinct Characters|Easy|
|30|Substring with Concatenation of All Words|Hard|

**Remember:** Fixed window size + frequency comparison.

## 6. Pattern 5 — Minimum Covering Window

**Advanced.** Find the smallest substring containing all required characters, including duplicates. Extra characters are permitted.

|**Window for target AABC**|**Valid?**|**Reason**|
|---|---|---|
|ABC|No|Missing one A|
|ABBC|No|Missing one A|
|AABC|Yes|Exact requirements|
|AXABYC|Yes|All requirements present|
|AAABBC|Yes|Extras allowed|

### Core idea

|**Variable**|**Purpose**|
|---|---|
|need|Required frequencies|
|window|Current frequencies|
|required|Number of distinct required characters|
|formed|Number of requirements satisfied|
|left|Starting position|
|best_start|Start of best answer|
|best_length|Length of best answer|

Valid when `formed == required` .

### General template

```python
for right in range(len(s)):
    update_window(s[right])
    update_formed()
    while formed == required:
        update_minimum_result()
        remove_from_window(s[left])
        update_formed()
        left += 1
```

### Example — Minimum Window Substring (76)

`s = "ADOBECODEBANC"` , `t = "ABC"` → `"BANC"` .

![Figure 10](images/Sliding_Window_Python/figure-10.png)

**Figure 10.** The first covering window is ADOBEC; the shortest is BANC. Extra characters are allowed.

```python
from collections import Counter, defaultdict
def minWindow(s, t):
    if not s or not t:
        return ""
    need = Counter(t)
    window = defaultdict(int)
    required = len(need)
    formed = 0
    left = 0
    best_start = 0
    best_length = float('inf')
    for right, char in enumerate(s):
        if char in need:
            window[char] += 1
            if window[char] == need[char]:
                formed += 1
        while formed == required:
            current_length = right - left + 1
            if current_length < best_length:
                best_length = current_length
                best_start = left
            outgoing = s[left]
            if outgoing in need:
                window[outgoing] -= 1
                if window[outgoing] < need[outgoing]:
                    formed -= 1
            left += 1
    if best_length == float('inf'):
        return ""
    return s[best_start:best_start + best_length]
```

|**Right**|**Valid windows being minimized**|**Best**|
|---|---|---|
|0–4|Not yet covered|—|
|5|ADOBEC|ADOBEC|
|6–9|Missing A|ADOBEC|
|10|DOBECODEBA through CODEBA|ADOBEC|
|11|Missing C|ADOBEC|
|12|ODEBANC, DEBANC, EBANC, BANC|BANC|

Expected time O(n + m); auxiliary space O(distinct characters in t), excluding returned string. Unlike exact frequency matching, a requirement remains satisfied even with extra copies: if `need['A'] = 2` , counts 2, 3 and 4 satisfy it, but 1 does not.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|76|Minimum Window Substring|Hard|
|1234|Replace the Substring for Balanced String|Medium|
|3297|Count Substrings That Can Be Rearranged to Contain a String I|Medium|
|3298|Count Substrings That Can Be Rearranged to Contain a String II|Hard|

## 7. Pattern 6 — Counting Valid Subarrays

**Advanced.** Count contiguous subarrays or substrings satisfying a condition. If all suffixes of a valid window are valid and the left endpoint is the earliest valid start, the number of valid subarrays ending at right is **right − left + 1** .

![Figure 11](images/Sliding_Window_Python/figure-11.png)

**Figure 11.** All three suffixes end at the same right pointer and have product less than 30.

### General template

```python
left = 0
count = 0
for right in range(len(nums)):
    add(nums[right])
    while window_is_invalid():
        remove(nums[left])
        left += 1
    count += right - left + 1
return count
```

### Example — Subarray Product Less Than K (713)

For positive integers, count contiguous subarrays with product strictly less than k. `nums = [10, 5, 2, 6]` , `k = 100` → `8` .

```python
def numSubarrayProductLessThanK(nums, k):
    if k <= 1:
        return 0
    left = 0
    product = 1
    count = 0
    for right in range(len(nums)):
        product *= nums[right]
        while product >= k:
            product //= nums[left]
            left += 1
        count += right - left + 1
    return count
```

Integer division is exact because the outgoing element is a factor of the product.

|**Right**|**Valid window**|**Product**|**New subarrays**|**Total**|
|---|---|---|---|---|
|0|[10]|10|1|1|
|1|[10,5]|50|2|3|
|2|[5,2]|10|2|5|
|3|[5,2,6]|60|3|8|

Time O(n) under the usual arithmetic cost model; auxiliary space O(1).

### Variation — Count windows containing a required condition

Number of Substrings Containing All Three Characters (1358). If a window contains a, b, c, all right extensions also contain them. **Valid extensions = n − right.**

```python
from collections import defaultdict
def numberOfSubstrings(s):
    freq = defaultdict(int)
    left = 0
    count = 0
    for right, char in enumerate(s):
        freq[char] += 1
        while all(freq[c] > 0 for c in 'abc'):
            count += len(s) - right
            freq[s[left]] -= 1
            left += 1
    return count
```

|**Validity property**|**Formula**|
|---|---|
|Removing elements preserves validity|right - left + 1|
|Extending to the right preserves validity|n - right|

Count groups rather than individual windows. The formulas eliminate quadratic enumeration.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|713|Subarray Product Less Than K|Medium|
|1358|Number of Substrings Containing All Three Characters|Medium|
|2302|Count Subarrays With Score Less Than K|Hard|
|2444|Count Subarrays With Fixed Bounds|Hard; boundary tracking|
|2962|Count Subarrays Where Max Element Appears at Least K Times|Medium|

## 8. Pattern 7 — Exactly K Sliding Window

**Advanced.** Count subarrays containing exactly k occurrences, distinct elements, odd numbers or another integer-valued property. An exact condition may not support direct shrinking: removing from a window with exactly three distinct elements could invalidate it.

**exactly(k) = atMost(k) − atMost(k − 1)**

![Figure 12](images/Sliding_Window_Python/figure-12.png)

**Figure 12.** At-most counts form nested sets; subtract the smaller set to isolate exactly K.

### General template

```python
def exactlyK(nums, k):
    return atMostK(nums, k) - atMostK(nums, k - 1)
def atMostK(nums, k):
    if k < 0:
        return 0
    left = 0
    count = 0
    for right in range(len(nums)):
        add(nums[right])
        while window_is_invalid():
            remove(nums[left])
            left += 1
        count += right - left + 1
    return count
```

The helper must count the relevant at-most constraint.

### Example — Subarrays with K Different Integers (992)

`nums = [1, 2, 1, 2, 3]` , `k = 2` → `7` .

```python
from collections import defaultdict
def subarraysWithKDistinct(nums, k):
    def atMost(k):
        if k < 0:
            return 0
        freq = defaultdict(int)
        left = 0
        count = 0
        for right, num in enumerate(nums):
            freq[num] += 1
            while len(freq) > k:
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    del freq[nums[left]]
                left += 1
            count += right - left + 1
        return count
    return atMost(k) - atMost(k - 1)
```

|**Right**|**At most 2 ending here**|**At most 1 ending here**|**Exactly 2 ending here**|
|---|---|---|---|
|0|1|1|0|
|1|2|1|1|
|2|3|1|2|
|3|4|1|3|
|4|2|1|1|
|Total|12|5|7|

Expected time O(n), two linear traversals. Space O(min(n, k + 1)) for positive k.

### Variation — Exactly K odd numbers (1248)

```python
def numberOfSubarrays(nums, k):
    def atMost(k):
        if k < 0:
            return 0
        left = 0
        odd_count = 0
        result = 0
        for right, num in enumerate(nums):
            odd_count += num % 2
            while odd_count > k:
                odd_count -= nums[left] % 2
                left += 1
            result += right - left + 1
        return result
    return atMost(k) - atMost(k - 1)
```

### Variation — Binary Subarrays With Sum (930)

```python
def numSubarraysWithSum(nums, goal):
    def atMost(target):
        if target < 0:
            return 0
        left = 0
        window_sum = 0
        count = 0
        for right, num in enumerate(nums):
            window_sum += num
            while window_sum > target:
                window_sum -= nums[left]
                left += 1
            count += right - left + 1
        return count
    return atMost(goal) - atMost(goal - 1)
```

Works for nonnegative integers; shrinking cannot increase the sum. Does not work in general for negative integers.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|1248|Count Number of Nice Subarrays|Medium|
|930|Binary Subarrays With Sum|Medium|
|992|Subarrays with K Different Integers|Hard|
|3306|Count of Substrings Containing Every Vowel and K Consonants II|Medium; adapted exact-K|

**Remember:** exactly(k) = atMost(k) − atMost(k−1). Alternatively, exactly(k) = atLeast(k) − atLeast(k+1) when atleast is easier to implement.

## 9. Pattern 8 — Monotonic Deque

**Advanced.** Efficiently find the maximum or minimum in a moving window. If `[5, 3, 2]` loses 5, the next largest element must be found without scanning again.

|**Data structure**|**Total time**|
|---|---|
|Scan every window|O(n × k)|
|Heap with lazy deletion|O(n log n) worst case|
|Balanced ordered structure|O(n log k)|
|Monotonic deque|O(n)|

Maintain candidate indices in monotonic value order: decreasing for maximum, increasing for minimum. Storing indices allows easy expiration.

![Figure 13](images/Sliding_Window_Python/figure-13.png)

**Figure 13.** A new 4 dominates 3 and 1; those candidates expire earlier and cannot become maximum.

### General template

```python
from collections import deque
dq = deque()
result = []
for right in range(len(nums)):
    # Remove expired indices
    while dq and dq[0] <= right - k:
        dq.popleft()
    # Remove smaller or equal candidates
    while dq and nums[dq[-1]] <= nums[right]:
        dq.pop()
    dq.append(right)
    if right >= k - 1:
        result.append(nums[dq[0]])
return result
```

Reverse the value comparison for minimum.

### Example — Sliding Window Maximum (239)

`nums = [1, 3, -1, -3, 5, 3, 6, 7]` , `k = 3` → `[3, 3, 5, 5, 6, 7]` .

```python
from collections import deque
def maxSlidingWindow(nums, k):
    dq = deque()
    result = []
    for right in range(len(nums)):
        while dq and dq[0] <= right - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= nums[right]:
            dq.pop()
        dq.append(right)
        if right >= k - 1:
            result.append(nums[dq[0]])
    return result
```

![Figure 14](images/Sliding_Window_Python/figure-14.png)

**Figure 14.** Eight deque states, with candidate values and the maximum once a full window exists.

Each index is appended once and removed at most once. Despite nested while loops, total deque operations are linear. Time O(n); auxiliary space O(k), excluding output.

### Advanced variation — Two monotonic deques (1438)

Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit: maintain one decreasing deque for maximum and one increasing deque for minimum. Valid when max(window) − min(window) ≤ limit.

```python
from collections import deque
def longestSubarray(nums, limit):
    max_dq = deque()
    min_dq = deque()
    left = 0
    result = 0
    for right, num in enumerate(nums):
        while max_dq and nums[max_dq[-1]] <= num:
            max_dq.pop()
        while min_dq and nums[min_dq[-1]] >= num:
            min_dq.pop()
        max_dq.append(right)
        min_dq.append(right)
        while nums[max_dq[0]] - nums[min_dq[0]] > limit:
            if max_dq[0] == left:
                max_dq.popleft()
            if min_dq[0] == left:
                min_dq.popleft()
            left += 1
        result = max(result, right - left + 1)
    return result
```

Combines Pattern 2 with Pattern 8. Time O(n); space O(n) worst case.

### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|239|Sliding Window Maximum|Hard|
|1438|Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit|Medium|
|1696|Jump Game VI|Medium|
|1425|Constrained Subsequence Sum|Hard|
|862|Shortest Subarray with Sum at Least K|Hard; prefix sum variation|

**Remember:** Remove expired indices → remove dominated candidates → insert → process.

## 10. Pattern recognition decision tree

![Figure 15](images/Sliding_Window_Python/figure-15.png)

**Figure 15.** Choose a pattern by window size and objective; verify monotonic validity for variable windows.

|**If the problem asks for...**|**Think of...**|
|---|---|
|Maximum sum or average of size K|Fixed window|
|Longest unique substring|Set or last-seen map|
|Longest with at most K distinct|Frequency map|
|Longest after K replacements|Window size − max frequency|
|Longest after flipping K zeros|Violation counter|
|Minimum length with sum ≥ target|Shrink while valid|
|Find all permutations|Fixed frequency matching|
|Smallest substring containing target|Minimum covering|
|Number of valid subarrays|right - left + 1|

|**If the problem asks for...**|**Think of...**|
|---|---|
|Number of valid extensions|n - right|
|Exactly K distinct elements|At-most subtraction|
|Maximum in every window|Decreasing deque|
|Minimum in every window|Increasing deque|
|Median in every window|Two heaps / ordered structure|

## 11. Data structures and complexity

### Data structure selection

|**Structure**|**Use case**|**Typical update cost**|
|---|---|---|
|Integer|Sum, zeros, count|O(1)|
|Set|Unique elements|O(1) average|
|Dictionary|Frequency, last index|O(1) average|
|Counter|Character frequencies|O(1) average per update|
|defaultdict(int)|Frequency tracking|O(1) average|
|Array of size 26|Lowercase character frequencies|O(1)|
|Deque|Maximum/minimum|O(1) amortized|
|Heap|Extremes, median|O(log heap size)|
|Balanced ordered structure|Sorted window|O(log k)|

```python
from collections import Counter, defaultdict, deque
import heapq
```

|**Operation**|**Python syntax**|
|---|---|
|Add frequency|`freq[x] += 1`|
|Decrease frequency|`freq[x] -= 1`|
|Delete frequency|`del freq[x]`|
|Add to set|`seen.add(x)`|
|Remove from set|`seen.remove(x)`|
|Add to deque|`dq.append(x)`|
|Remove front|`dq.popleft()`|
|Remove back|`dq.pop()`|
|Get front|`dq[0]`|
|Get back|`dq[-1]`|

Most problems need only a variable, set, dictionary or deque.

### Why is Sliding Window usually O(n)?

```python
left = 0
for right in range(n):
    while window_is_invalid():
        left += 1
```

Neither pointer moves backward.

![Figure 16](images/Sliding_Window_Python/figure-16.png)

**Figure 16.** Both pointers move forward at most n times; total pointer movement is linear.

At most approximately 2n pointer movements: O(n+n) = O(n). This is amortized analysis. The whole algorithm is linear only if adding, removing and validating cost O(1) average or amortized. Recomputing a whole window can still cost O(n × k).

## 12. When not to use Sliding Window

### Negative numbers in variable sum-based windows

`nums = [4, -3, 2]` , `target = 3` . To find the longest subarray with sum at most 3, a standard window discards 4 immediately, yet the entire array sums to 3. The correct answer is 3.

![Figure 17](images/Sliding_Window_Python/figure-17.png)

**Figure 17.** Discarding 4 when it first violates the limit loses the optimal window.

This limitation does not apply to fixed-size windows, which handle negative numbers.

### Exact subarray sum with arbitrary integers (560)

Use Prefix Sum + Hash Map.

```python
from collections import defaultdict
def subarraySum(nums, k):
    freq = defaultdict(int)
    freq[0] = 1
    prefix_sum = 0
    result = 0
    for num in nums:
        prefix_sum += num
        result += freq[prefix_sum - k]
        freq[prefix_sum] += 1
    return result
```

### Noncontiguous subsequences

For `nums = [1, 2, 3, 4, 5]` , `[2, 3, 4]` is a subarray; `[1, 3, 5]` is a subsequence. For noncontiguous subsequences, consider dynamic programming, greedy algorithms or backtracking.

|**Problem**|**Better technique**|
|---|---|
|Exact subarray sum with negatives|Prefix sum + hashing|
|Shortest subarray sum ≥ K with negatives|Prefix sum + monotonic deque|
|Maximum sum of any subarray|Kadane's algorithm|
|Longest increasing subsequence|DP / binary search|
|Pair sum in sorted array|Opposite-direction two pointers|
|Median in every window|Two heaps / ordered structure|
|Static range sum queries|Prefix sum|

## 13. Sliding Window vs. Two Pointers vs. Prefix Sum

Sliding Window is a specialized application of Two Pointers.

![Figure 18](images/Sliding_Window_Python/figure-18.png)

**Figure 18.** Two pointers may converge; sliding windows move forward; prefix sums subtract cumulative totals.

|**Feature**|**Two Pointers**|**Sliding Window**|**Prefix Sum**|
|---|---|---|---|
|Contiguous range|Not always|Yes|Usually for range queries|
|Dynamic window|Not always|Yes|No|
|Pointers forward|Depends|Yes|Not required|
|Sorted input|Sometimes|No|No|
|Negative range sums|Depends|Fixed; limited variable cases|Yes|
|Common goal|Pair finding|Optimize/count ranges|Range calculation|

## 14. Common mistakes

### 1. Incorrect window length

Wrong: `right - left` . Correct for inclusive endpoints: `right - left + 1` .

### 2. Using if instead of while

```python
# Incorrect for the general invariant
if window_is_invalid():
    remove(nums[left])
    left += 1
# Correct
while window_is_invalid():
    remove(nums[left])
    left += 1
```

Several elements may need removal. Some specialized maximum-length solutions use if intentionally.

### 3. Updating the result at the wrong time

```python
# Longest window
while invalid:
    shrink()
result = max(result, window_length)
# Shortest window
while valid:
    result = min(result, window_length)
    shrink()
```

### 4. Forgetting zero-frequency keys

```python
freq[x] -= 1
if freq[x] == 0:
    del freq[x]
```

Otherwise len(freq) can overcount distinct elements.

### 5. Recalculating the window

```python
# Inefficient
window_sum = sum(nums[left:right + 1])
# Incremental updates when sliding
window_sum += nums[right]
window_sum -= nums[left]
```

### 6. Incorrect initialization

Maximum sum (including negatives): `float('-inf')` . Minimum length: `float('inf')` . Maximum length and counts: `0` .

### 7. Moving left backward

Wrong: `left = last_seen[char] + 1` . Correct: `left = max(left, last_seen[char] + 1)` .

### 8. Applying counting formulas blindly

`right - left + 1` counts valid suffixes only when removing elements preserves validity and left is the earliest valid start. It does not automatically count exactly K distinct or exactly a sum.

### 9. Ignoring edge cases

Consider empty input, size one, size equal to input length, invalid sizes, all identical/distinct elements, negatives, zeros, impossible conditions and duplicate required characters. Examples assume the corresponding problem constraints; reusable functions should validate inputs such as `1 <= k <= len(nums)` .

## 15. Master Sliding Window cheat sheet

### Template A — Fixed-size window

```python
left = 0
for right in range(n):
    add(nums[right])
    if right - left + 1 > k:
        remove(nums[left])
        left += 1
    if right - left + 1 == k:
        update_result()
```

### Template B — Longest valid window

```python
left = 0
result = 0
for right in range(n):
    add(nums[right])
    while invalid():
        remove(nums[left])
        left += 1
    result = max(result, right - left + 1)
```

### Template C — Shortest valid window

```python
left = 0
result = float('inf')
for right in range(n):
    add(nums[right])
    while valid():
        result = min(result, right - left + 1)
        remove(nums[left])
        left += 1
```

### Template D — Count valid windows

```python
left = 0
result = 0
for right in range(n):
    add(nums[right])
    while invalid():
        remove(nums[left])
        left += 1
    result += right - left + 1
```

### Template E — Count valid extensions

```python
left = 0
result = 0
for right in range(n):
    add(nums[right])
    while valid():
        result += n - right
        remove(nums[left])
        left += 1
```

### Template F — Exactly K

```python
return atMost(k) - atMost(k - 1)
```

### Template G — Frequency matching

```python
need = Counter(pattern)
window = Counter()
left = 0
for right, char in enumerate(s):
    window[char] += 1
    if right - left + 1 > len(pattern):
        window[s[left]] -= 1
        if window[s[left]] == 0:
            del window[s[left]]
        left += 1
    if window == need:
        process_match()
```

### Template H — Monotonic deque

```python
dq = deque()
for right in range(n):
    while dq and dq[0] <= right - k:
        dq.popleft()
    while dq and nums[dq[-1]] <= nums[right]:
        dq.pop()
    dq.append(right)
    if right >= k - 1:
        process(nums[dq[0]])
```

Placeholder functions represent problem-specific operations, not built-ins.

### One-table revision summary

|**Pattern**|**Shrink when**|**Result operation**|
|---|---|---|
|Fixed|Size > K|Process size = K|
|Longest|Invalid|max(length)|
|Shortest|Valid|min(length) before shrinking|
|Frequency matching|Size > K|Compare frequencies|
|Minimum covering|All requirements satisfied|min(length) before shrinking|

|**Pattern**|**Shrink when**|**Result operation**|
|---|---|---|
|Count valid|Invalid|count += length|
|Count extensions|Valid|count += n - right|
|Exactly K|At-most constraint violated|atMost(k) - atMost(k-1)|
|Monotonic deque|Expired/dominated candidates|nums[dq[0]]|

## 16. Recommended practice roadmap

The progression introduces one concept at a time. Mark each completed problem in the checklist.

![Figure 19](images/Sliding_Window_Python/figure-19.png)

**Figure 19.** Print-friendly progress tracker; mark completed problems in the checklist below.

### Level 1 — Fundamentals

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|□|643. Maximum Average Subarray I|Easy|
|□|1456. Maximum Number of Vowels in a Substring of Given Length|Medium|
|□|1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold|Medium|

### Level 2 — Variable windows

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|□|3. Longest Substring Without Repeating Characters|Medium|
|□|209. Minimum Size Subarray Sum|Medium|
|□|904. Fruit Into Baskets|Medium|
|□|1004. Max Consecutive Ones III|Medium|
|□|424. Longest Repeating Character Replacement|Medium|

### Level 3 — Frequency-based windows

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|□|567. Permutation in String|Medium|
|□|438. Find All Anagrams in a String|Medium|
|□|2461. Maximum Sum of Distinct Subarrays With Length K|Medium|
|□|76. Minimum Window Substring|Hard|

### Level 4 — Counting windows

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|□|713. Subarray Product Less Than K|Medium|
|□|1358. Number of Substrings Containing All Three Characters|Medium|
|□|1248. Count Number of Nice Subarrays|Medium|
|□|930. Binary Subarrays With Sum|Medium|
|□|992. Subarrays with K Different Integers|Hard|

### Level 5 — Advanced windows

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|□|239. Sliding Window Maximum|Hard|
|□|1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit|Medium|
|□|2302. Count Subarrays With Score Less Than K|Hard|
|□|862. Shortest Subarray with Sum at Least K|Hard|

### Suggested seven-day study plan

|**Day**|**Focus**|**Problems**|
|---|---|---|
|1|Fixed-size windows|643, 1456, 1343|
|2|Longest and shortest|3, 209, 904|
|3|Constraint-based|1004, 424, 2461|
|4|Frequency and covering|567, 438, 76|
|5|Counting windows|713, 1358, 1248|
|6|Exactly K and deque|930, 992, 239|
|7|Combined and advanced|1438, 2302, 862|

Problem 862 is an extension into prefix sums and monotonic deques, not a conventional sliding window.

## 17. Pattern recognition quiz

Identify the technique before consulting the answers.

##### 1. Find the maximum sum of a subarray of length 5.

□ A. Fixed-size window   |   □ B. Shortest valid window   |   □ C. Prefix sum + hashing

##### 2. Find the longest substring with at most 3 distinct characters.

□ A. Frequency matching   |   □ B. Longest valid window   |   □ C. Shortest valid window

##### 3. Find the smallest positive-integer subarray with sum at least 20.

□ A. Longest valid window   |   □ B. Fixed-size window   |   □ C. Shortest valid window

##### 4. Count subarrays with exactly 4 distinct integers.

□ A. Exactly K window   |   □ B. Monotonic deque   |   □ C. Fixed-size window

##### 5. Find all starting positions of anagrams of a given string.

□ A. Minimum covering window   |   □ B. Frequency matching window   |   □ C. Longest valid window

##### 6. Find the maximum element in every window of size K.

- A. Hash set   |   □ B. Prefix sum   |   □ C. Monotonic deque

##### 7. Count subarrays with sum exactly K when negatives are allowed.

□ A. Standard variable window   |   □ B. Prefix sum + hashing   |   □ C. Exactly K using atMost

##### 8. Count positive-integer subarrays whose product is less than K.

- A. Count valid windows   |   □ B. Minimum covering window   |   □ C. Frequency matching

### Answer key

Score: ____ / 8

**1. A — Fixed-size window.** The size is explicitly fixed at 5.

**2. B — Longest valid window.** Shrink whenever distinct characters exceed three.

**3. C — Shortest valid window.** Shrink while sum remains at least 20, recording minimum length.

**4. A — Exactly K window.** atMost(4) minus atMost(3); distinct count is not window length.

**5. B — Frequency matching window.** Use fixed size and compare frequencies.

**6. C — Monotonic deque.** A decreasing deque maintains maximum candidates.

**7. B — Prefix sum + hashing.** Negative values break the monotonic behavior of standard sum windows.

**8. A — Count valid windows.** After restoring validity, add right - left + 1.

## 18. Interview problem-solving framework

Before writing code, identify the following.

|**Question**|**Example answer**|
|---|---|
|What is the window?|A contiguous substring|
|Fixed or variable?|Variable|
|What state is maintained?|Character frequency map|
|What makes it valid?|At most K distinct characters|
|When to expand?|Every iteration|

|**Question**|**Example answer**|
|---|---|
|When to shrink?|Distinct characters exceed K|
|When to update?|After restoring validity|
|Complexity?|O(n) expected time, O(k+1) auxiliary space|

### Establish a window invariant

An invariant is a property that remains true at a specific point in every iteration. Example: after shrinking, the current window contains at most K distinct elements. Establishing the invariant makes implementation and the correctness explanation easier.

## 19. Final revision notes

![Figure 20](images/Sliding_Window_Python/figure-20.png)

**Figure 20.** For shortest windows, update during the shrinking loop, before removal.

### Essential formulas

|**Concept**|**Formula**|
|---|---|
|Window length|right - left + 1|
|Updated sum|sum + incoming - outgoing|
|Valid suffixes|right - left + 1|
|Valid extensions|n - right|
|Exactly K|atMost(k) - atMost(k-1)|
|Character replacements|window_length - max_frequency|
|Expired deque index|dq[0] <= right - k|

### Top ten must-solve problems

|**Priority**|**LeetCode**|**Problem**|
|---|---|---|
|1|643|Maximum Average Subarray I|
|2|3|Longest Substring Without Repeating Characters|
|3|209|Minimum Size Subarray Sum|
|4|904|Fruit Into Baskets|
|5|424|Longest Repeating Character Replacement|
|6|567|Permutation in String|
|7|713|Subarray Product Less Than K|
|8|76|Minimum Window Substring|
|9|992|Subarrays with K Different Integers|
|10|239|Sliding Window Maximum|

These cover the eight major patterns.

**The ultimate goal is not to memorize individual solutions. Recognize the validity condition, decide when to expand or shrink, maintain state efficiently, and update the result at the correct time.** Most Sliding Window problems then become variations of a small number of reusable templates.
