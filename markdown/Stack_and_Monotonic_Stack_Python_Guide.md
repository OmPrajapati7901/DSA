**DATA STRUCTURES & ALGORITHMS / PYTHON STUDY GUIDE**

# Stack & Monotonic Stack

### A comprehensive, structured, pattern-based guide

Learn to recognize stack problems, choose the correct invariant, implement reusable Python templates, and progress from basic LIFO operations to advanced boundary and contribution techniques.

**Scope:** Traditional stacks · Monotonic stacks · Applied patterns · Master templates · Practice roadmap · Quick revision

## 1. What is a Stack?

A stack is a linear data structure following **LIFO (Last In, First Out)** . The last element inserted is the first element removed.

![Figure 1](images/Stack_and_Monotonic_Stack_Python_Guide/figure-01.png)

**Figure 1.** LIFO illustrated in seven stages. The topmost value is removed first; after all pops the stack is empty.

#### 1.1 Stack implementation in Python

```python
stack = []
stack.append(10)  # Push
stack.append(20)
stack.append(30)
print(stack[-1])  # Peek: 30
print(stack.pop())  # Pop: 30
print(not stack)  # Empty? False
print(len(stack))  # Size: 2
```

#### 1.2 Time complexity

|**Operation**|**Python**|**Time**|
|---|---|---|
|Push|stack.append(x)|O(1) amortized|
|Pop|stack.pop()|O(1) amortized|
|Peek|stack[-1]|O(1)|
|Is empty|not stack|O(1)|
|Size|len(stack)|O(1)|
|Search|x in stack|O(n)|

Space: O(n) to store n elements.

## 2. How to recognize a Stack problem

|**Problem clue**|**Likely pattern**|
|---|---|
|Matching parentheses or brackets|Matching stack|
|Nested expressions|Parsing stack|
|Remove adjacent duplicates|Cancellation stack|
|Objects colliding|Simulation stack|
|Undo last operation|History stack|
|Evaluate mathematical expressions|Expression stack|
|Next / previous greater or smaller|Monotonic stack|
|Days until warmer temperature|Monotonic stack|
|Consecutive smaller or equal values|Monotonic stack|
|Largest rectangle in histogram|Boundary monotonic stack|
|Sum of subarray minimums|Contribution monotonic stack|
|Remove digits to minimize number|Greedy monotonic stack|
|Depth-first traversal|Traversal stack|

**Core intuition:** A stack is useful when the most recently stored element is the first element you need to inspect, resolve, match, or remove.

## 3. Stack pattern classification

![Figure 2](images/Stack_and_Monotonic_Stack_Python_Guide/figure-02.png)

**Figure 2.** Traditional stacks process LIFO relationships; monotonic stacks maintain an ordering invariant for efficient neighbor and boundary queries.

##### PART A / TRADITIONAL STACK PATTERNS

## 4. Pattern 1: Matching and balancing

**Use when:** Match opening and closing symbols or validate nested structures, including brackets, HTML tag matching, and nested expressions.

#### Example: Valid Parentheses (LeetCode 20)

```text
Input:  "([{}])"   Output: True
Input:  "([)]"     Output: False
```

Every closing bracket must match the most recent unmatched opening bracket. This is exactly LIFO.

```python
def isValid(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack
```

**Dry run: "([])"**

|**Character**|**Operation**|**Stack**|
|---|---|---|
|(|Push|['(']|
|[|Push|['(', '[']|
|]|Match and pop|['(']|
|)|Match and pop|[]|

The final stack is empty, so the string is valid. **Complexity:** O(n) time, O(n) space. **Pattern takeaway:** Store unmatched opening elements and resolve them when their closing elements arrive.

## 5. Pattern 2: Cancellation and adjacent removal

**Use when:** Adjacent elements cancel, merge, or disappear according to a condition (adjacent duplicates, backspace string comparison, consecutive-character groups).

#### Example: Remove All Adjacent Duplicates (1047)

```python
Input: "abbaca"   Output: "ca"
def removeDuplicates(s):
    stack = []
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)
    return ''.join(stack)
```

|**Character**|**Operation**|**Stack**|
|---|---|---|
|a|Push|a|
|b|Push|ab|
|b|Cancel|a|
|a|Cancel|Empty|
|c|Push|c|
|a|Push|ca|

#### General template

```python
stack = []
for x in elements:
    if stack and can_cancel(stack[-1], x):
        stack.pop()
    else:
        stack.append(x)
```

**Complexity:** O(n) time, O(n) space.

**Pattern takeaway:** The stack remembers surviving elements and automatically exposes newly adjacent elements after removal.

## 6. Pattern 3: Simulation and collisions

**Use when:** A new element can interact with multiple previously processed elements.

#### Example: Asteroid Collision (735)

Positive numbers move right; negative numbers move left. When two collide, the smaller explodes; equal sizes both explode. A collision occurs only if the stack top is positive and the incoming asteroid is negative.

```python
Input: [10, 2, -5]   Output: [10]
def asteroidCollision(asteroids):
    stack = []
    for a in asteroids:
        alive = True
        while stack and stack[-1] > 0 and a < 0:
            if stack[-1] < -a:
                stack.pop()
            elif stack[-1] == -a:
                stack.pop()
                alive = False
                break
            else:
                alive = False
                break
        if alive:
            stack.append(a)
    return stack
```

![Figure 3](images/Stack_and_Monotonic_Stack_Python_Guide/figure-03.png)

**Figure 3.** One incoming asteroid can destroy several previously stored asteroids before it is stopped or survives.

**Complexity:** O(n) time, O(n) space. Each asteroid is pushed and popped at most once.

**Pattern takeaway:** Use while instead of if when an incoming element may interact repeatedly with the stack top.

## 7. Pattern 4: Expression evaluation

**Use when:** Operators depend on previously encountered operands.

**Example: Evaluate Reverse Polish Notation (150)**

```python
Input: ["2", "1", "+", "3", "*"]
Output: 9  # (2 + 1) * 3
def evalRPN(tokens):
    stack = []
    for token in tokens:
        if token not in {"+", "-", "*", "/"}:
            stack.append(int(token))
            continue
        b = stack.pop()
        a = stack.pop()
        if token == "+":
            stack.append(a + b)
        elif token == "-":
            stack.append(a - b)
        elif token == "*":
            stack.append(a * b)
        else:
            # Integer division truncated toward zero
            q = abs(a) // abs(b)
            stack.append(-q if (a < 0) != (b < 0) else q)
    return stack[-1]
```

|**Token**|**Stack**|
|---|---|
|2|[2]|
|1|[2, 1]|
|+|[3]|
|3|[3, 3]|
|*|[9]|

**Important:** The first popped value is the right operand. a - b is not equivalent to b - a. **Complexity:** O(n) time, O(n) space, assuming fixed-size arithmetic.

## 8. Pattern 5: Auxiliary stack

**Use when:** You need to maintain extra information while supporting standard stack operations efficiently.

#### Example: Min Stack (155)

Design a stack supporting push, pop, top, and retrieving the minimum in O(1) time. Store the minimum so far along with each element.

```python
class MinStack:
    def __init__(self):
        self.stack = []
    def push(self, val):
        current_min = (
            min(val, self.stack[-1][1])
            if self.stack else val
        )
        self.stack.append((val, current_min))
    def pop(self):
        self.stack.pop()
    def top(self):
        return self.stack[-1][0]
    def getMin(self):
        return self.stack[-1][1]
```

![Figure 4](images/Stack_and_Monotonic_Stack_Python_Guide/figure-04.png)

**Figure 4.** Each level remembers its minimum. Popping 2 restores the previous minimum, 3, without scanning the stack.

**Complexity:** O(1) amortized per operation with a Python list; O(n) total space. **Pattern takeaway:** Store historical state with each element so removing an element restores the previous state.

## 9. What is a Monotonic Stack?

A **monotonic stack** maintains its elements in increasing or decreasing order. Whenever a new element violates the required order, elements are removed until the order is restored. Throughout this guide, increasing and decreasing refer to bottom-to-top order. Equal elements may be allowed, depending on the comparison.

![Figure 5](images/Stack_and_Monotonic_Stack_Python_Guide/figure-05.png)

**Figure 5.** Increasing stacks are typically used for smaller elements and minimum boundaries; decreasing stacks for greater elements and maximum boundaries.

#### 9.1 Increasing stack template

```python
stack = []
for x in nums:
    while stack and stack[-1] > x:
        stack.pop()
    stack.append(x)
```

Maintains non-decreasing order.

#### 9.2 Decreasing stack template

```python
stack = []
for x in nums:
    while stack and stack[-1] < x:
        stack.pop()
    stack.append(x)
```

Maintains non-increasing order.

#### 9.3 Why is a Monotonic Stack useful?

Find the first greater element to the right of every element. A brute-force approach searches to the right of each element.

```python
nums = [2, 1, 5, 3, 4]
answer = [5, 5, -1, 4, -1]
def nextGreaterBruteForce(nums):
    n = len(nums)
    ans = [-1] * n
    for i in range(n):
        for j in range(i + 1, n):
            if nums[j] > nums[i]:
                ans[i] = nums[j]
                break
    return ans
```

Brute force takes O(n²) time. A monotonic stack stores elements whose answers are not yet known. A greater value resolves the smaller waiting elements, reducing the complexity to O(n).

![Figure 6](images/Stack_and_Monotonic_Stack_Python_Guide/figure-06.png)

**Figure 6.** Illustrative asymptotic growth rates, not measured execution times. Linear work grows far more slowly than quadratic work.

## 10. The two fundamental Monotonic Stack frameworks

#### Framework A: Resolve answers when popping

Store unresolved elements. The current element becomes the answer for elements that are popped.

```python
stack = []
ans = [-1] * len(nums)
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] < x:
        j = stack.pop()
        ans[j] = x
    stack.append(i)
```

Use for next greater/smaller elements, daily temperatures, and future-dependent problems.

#### Framework B: Read answers from the stack top

Remove elements that cannot be the answer. The remaining top is the answer for the current element.

```python
stack = []
ans = [-1] * len(nums)
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] <= x:
        stack.pop()
    if stack:
        ans[i] = nums[stack[-1]]
    stack.append(i)
```

Use for previous greater/smaller elements, stock spans, and boundary calculations.

|**Framework**|**When is the answer found?**|**Who receives the answer?**|
|---|---|---|
|Resolve on pop|During while|Popped element|
|Read stack top|After while|Current element|

Understanding this distinction is more important than memorizing individual solutions.

## 11. Pattern 6: Next Greater Element (NGE)

Find the nearest strictly greater element to the right of each element. The stack maintains non-increasing order and stores indices of unresolved elements.

```python
Input:  [2, 1, 5, 3, 4]
Output: [5, 5, -1, 4, -1]
def nextGreater(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            j = stack.pop()
            ans[j] = nums[i]
        stack.append(i)
    return ans
```

#### Step-by-step walkthrough

![Figure 7](images/Stack_and_Monotonic_Stack_Python_Guide/figure-07.png)

**Figure 7.** The full interactive dry run converted into seven static states. At 5, both 1 and 2 resolve to 5; at 4, 3 resolves to 4. Remaining elements have no next greater value.

#### Why store indices instead of values?

Indices allow access to position, distance, width, and original location. The algorithm remains unchanged.

```python
j = stack.pop()
ans[j] = nums[i]  # Greater value
ans[j] = i        # Greater element's index
ans[j] = i - j    # Distance to greater element
```

**Complexity:** O(n) time, O(n) space.

## 12. Pattern 7: Next Smaller Element (NSE)

Find the nearest strictly smaller element to the right. Use an increasing stack.

```python
Input:  [4, 8, 5, 2, 25]
Output: [2, 5, 2, -1, -1]
def nextSmaller(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            j = stack.pop()
            ans[j] = nums[i]
        stack.append(i)
    return ans
```

The significant change from next greater is the comparison operator: next greater pops when top < current; next smaller when top > current. **Complexity:** O(n) time, O(n) space.

## 13. Pattern 8: Previous Greater Element (PGE)

Find the nearest strictly greater element to the left. The answer is already available among previously processed elements.

```python
Input:  [2, 1, 5, 3, 4]
Output: [-1, 2, -1, 5, 5]
def previousGreater(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()
        if stack:
            ans[i] = nums[stack[-1]]
        stack.append(i)
    return ans
```

Remove previous elements smaller than or equal to the current value. The remaining top is the nearest strictly greater element. **Complexity:** O(n) time, O(n) space.

## 14. Pattern 9: Previous Smaller Element (PSE)

Find the nearest strictly smaller element to the left.

```python
Input:  [4, 8, 5, 2, 25]
Output: [-1, 4, 4, -1, 2]
def previousSmaller(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()
        if stack:
            ans[i] = nums[stack[-1]]
        stack.append(i)
    return ans
```

**Complexity:** O(n) time, O(n) space.

## 15. The four fundamental patterns — Cheat sheet

All four templates scan left to right and find strictly greater or smaller values.

|**Pattern**|**Pop condition**|**Answer found**|
|---|---|---|
|Next greater|top < current|During pop|
|Next smaller|top > current|During pop|
|Previous greater|top <= current|After popping|
|Previous smaller|top >= current|After popping|

![Figure 8](images/Stack_and_Monotonic_Stack_Python_Guide/figure-08.png)

**Figure 8.** For current value 4, the nearest greater values are 7 and 6; nearest smaller values are 2 and 1.

#### 15.1 Handling duplicate elements

Choosing between <, <=, >, and >= is critical. For nums = [2, 2, 3], strictly next greater returns [3, 3, -1]; next greater or equal returns [2, 3, -1].

|**Desired answer**|**Next: resolve on pop**|**Previous: read top**|
|---|---|---|
|Strictly greater|<|<=|
|Greater or equal|<=|<|
|Strictly smaller|>|>=|
|Smaller or equal|>=|>|

Always determine whether equal values qualify before choosing the comparison.

#### 15.2 Alternative: Scan from right to left

Next-element problems can also use Framework B by scanning right to left.

```python
def nextGreaterRightToLeft(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()
        if stack:
            ans[i] = nums[stack[-1]]
        stack.append(i)
    return ans
```

Both approaches take O(n) time. The correct comparison depends on whether you resolve popped elements or read the remaining stack top, not simply on the phrase "next greater."

##### PART C / APPLIED MONOTONIC STACK PATTERNS

The four fundamental patterns are building blocks. Most medium and hard monotonic stack problems are variations of these patterns.

## 16. Pattern 10: Distance to the next greater element

**Example: Daily Temperatures (739)**

Return the number of days until a warmer temperature.

```python
Input:  [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]
```

![Figure 9](images/Stack_and_Monotonic_Stack_Python_Guide/figure-09.png)

**Figure 9.** Temperature 75 at index 2 waits for 76 at index 6: 6 − 2 = 4 days.

```python
def dailyTemperatures(temperatures):
    n = len(temperatures)
    ans = [0] * n
    stack = []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            j = stack.pop()
            ans[j] = i - j
        stack.append(i)
    return ans
```

This is next greater element with distance instead of value: ans[j] = i - j. **Complexity:** O(n) time, O(n) space. **Recognition clue:** How long until a greater or smaller value appears? Think monotonic stack with indices.

## 17. Pattern 11: Circular Next Greater Element

**Example: Next Greater Element II (503)**

```python
Input:  [1, 2, 1]
Output: [2, -1, 2]
```

A circular array allows the search to wrap from the end back to the beginning. Simulate traversing twice with modulo arithmetic: i % n.

![Figure 10](images/Stack_and_Monotonic_Stack_Python_Guide/figure-10.png)

**Figure 10.** A circular scan revisits the first element after the last. Index 2 finds its next greater value at index 1 after wrapping.

```python
def nextGreaterElements(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(2 * n):
        idx = i % n
        while stack and nums[stack[-1]] < nums[idx]:
            j = stack.pop()
            ans[j] = nums[idx]
        # Only push during the first traversal
        if i < n:
            stack.append(idx)
    return ans
```

**Complexity:** O(n) time and space. Two traversals are still linear.

**Recognition clue:** Circular array + nearest greater/smaller usually means a monotonic stack with modulo indexing.

## 18. Pattern 12: Span and consecutive elements

#### Example: Online Stock Span (901)

Find the number of consecutive days, including today, with price less than or equal to today’s price. The span ends at a previous strictly greater price. Store pairs of price and accumulated span.

```python
Prices: [100, 80, 60, 70, 60, 75, 85]
Spans:  [  1,  1,  1,  2,  1,  4,  6]
```

![Figure 11](images/Stack_and_Monotonic_Stack_Python_Guide/figure-11.png)

**Figure 11.** On the final day, the span includes prices 80 through 85. The earlier price 100 stops the span.

```python
class StockSpanner:
    def __init__(self):
        self.stack = []
    def next(self, price):
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            previous_price, previous_span = self.stack.pop()
            span += previous_span
        self.stack.append((price, span))
        return span
```

|**Price**|**Stack (price, span)**|**Answer**|
|---|---|---|
|100|[(100, 1)]|1|
|80|[(100, 1), (80, 1)]|1|
|60|[(100, 1), (80, 1), (60, 1)]|1|
|70|[(100, 1), (80, 1), (70, 2)]|2|
|60|[(100, 1), (80, 1), (70, 2), (60, 1)]|1|
|75|[(100, 1), (80, 1), (75, 4)]|4|
|85|[(100, 1), (85, 6)]|6|

**Complexity:** O(1) amortized per call; O(n) worst-case space. A single call can take O(n).

**Pattern takeaway:** Store aggregated information when popped elements represent whole groups of previous elements.

## 19. Pattern 13: Boundary detection

Find how far an element can extend left and right before encountering a smaller or greater element.

#### Example: Largest Rectangle in Histogram (84)

```python
Input:  [2, 1, 5, 6, 2, 3]
Output: 10
```

![Figure 12](images/Stack_and_Monotonic_Stack_Python_Guide/figure-12.png)

**Figure 12.** The largest rectangle spans bars 5 and 6 with height 5 and width 2, giving area 10.

#### 19.1 Core intuition

Treat each bar as the minimum height of a rectangle. Find the nearest smaller bar on either side. The exclusive-boundary width is right - left - 1; area is height × width.

```python
# Height 5 at index 2
left = 1
right = 4
width = 4 - 1 - 1  # 2
area = 5 * 2       # 10
```

#### 19.2 Optimized one-pass solution

```python
def largestRectangleArea(heights):
    stack = []
    max_area = 0
    n = len(heights)
    for i in range(n + 1):
        # Virtual trailing zero flushes remaining bars
        current = heights[i] if i < n else 0
        while stack and heights[stack[-1]] > current:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            right = i
            width = right - left - 1
            max_area = max(max_area, height * width)
        if i < n:
            stack.append(i)
    return max_area
```

Assumes nonnegative heights. When popping, the current bar is strictly smaller; the remaining stack top is smaller or equal. Equal heights are retained, so the leftmost equal-height bar eventually covers the full width. A trailing virtual zero forces processing of positive bars remaining in an increasing histogram such as [1, 2, 3, 4, 5]. Zero-height bars contribute no area. **Complexity:** O(n) time, O(n) space.

**Recognition clue:** Largest rectangle, maximum width, or maximum area constrained by minimum heights often needs monotonic boundary detection.

## 20. Pattern 14: Contribution technique

Use for sums of minimums or maximums across all subarrays.

#### Example: Sum of Subarray Minimums (907)

```python
Input:  [3, 1, 2, 4]
Output: 17
```

|**Subarray**|**Minimum**|
|---|---|
|[3]|3|
|[1]|1|
|[2]|2|
|[4]|4|
|[3, 1]|1|
|[1, 2]|1|
|[2, 4]|2|
|[3, 1, 2]|1|
|[1, 2, 4]|1|
|[3, 1, 2, 4]|1|
|Total|17|

Enumerating all subarrays takes O(n²), even with a running minimum. Instead, ask how many subarrays have the current element as their designated minimum.

#### 20.1 Contribution formula

Let i be the current index, L the previous strictly smaller index, and R the next smaller or equal index. There are i - L possible left endpoints and R - i possible right endpoints.

**Contribution = arr[i] × (i - L) × (R - i)**

![Figure 13](images/Stack_and_Monotonic_Stack_Python_Guide/figure-13.png)

**Figure 13.** For the value 1 at index 1, two choices of start and three choices of end give six subarrays with minimum 1.

|**Element**|**Left choices**|**Right choices**|**Contribution**|
|---|---|---|---|
|3|1|1|3|
|1|2|3|6|
|2|1|2|4|
|4|1|1|4|
|Total|||17|

#### 20.2 Python solution

```python
def sumSubarrayMins(arr):
    MOD = 10**9 + 7
    n = len(arr)
    left = [-1] * n
    right = [n] * n
    stack = []
    # Previous strictly smaller
    for i in range(n):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        if stack:
            left[i] = stack[-1]
        stack.append(i)
    stack = []
    # Next smaller or equal
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1]
        stack.append(i)
    ans = 0
    for i in range(n):
        left_count = i - left[i]
        right_count = right[i] - i
        ans += arr[i] * left_count * right_count
    return ans % MOD
```

#### 20.3 Why are the comparison operators different?

Duplicate values can cause double-counting. For [2, 2], the three subarrays are [2] at index 0, [2] at index 1, and [2, 2]. If both boundaries are strictly smaller, both indices claim [2, 2]. Use asymmetric boundaries to give every subarray exactly one designated minimum.

|**Left boundary**|**Right boundary**|**Result**|
|---|---|---|
|Strictly smaller|Strictly smaller|Can double-count|
|Smaller or equal|Smaller or equal|Can undercount|
|Strictly smaller|Smaller or equal|Correct|
|Smaller or equal|Strictly smaller|Correct|

**Complexity:** O(n) time, O(n) space.

#### Related problem: Sum of Subarray Ranges (2104)

Apply the same contribution technique to maximums. Sum of ranges = sum of maximums − sum of minimums. This reduces a new problem to an existing pattern.

## 21. Pattern 15: Greedy Monotonic Stack

**Use when:** Remove or select elements to produce the lexicographically smallest or largest result while preserving relative order. Combine greedy decisions with a monotonic stack.

#### Example: Remove K Digits (402)

```text
Input: num = "1432219", k = 3
Output: "1219"
```

A larger digit before a smaller digit is a candidate for removal: "43" becomes "3" by removing 4. Improving an earlier digit is more valuable than improving a later digit, subject to the removal budget.

```python
def removeKdigits(num, k):
    stack = []
    for digit in num:
        while k > 0 and stack and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    # Remove remaining digits from the end
    while k > 0:
        stack.pop()
        k -= 1
    result = ''.join(stack).lstrip('0')
    return result or "0"
```

![Figure 14](images/Stack_and_Monotonic_Stack_Python_Guide/figure-14.png)

**Figure 14.** All eight states of the original interactive walkthrough. Three removals produce the final stack 1219.

#### Important edge case

For num = "12345", k = 2, digits are increasing, so no removal occurs in the main traversal. Remove the remaining two digits from the end; output "123". The stack may stop maintaining monotonic order once the removal budget is exhausted.

**Complexity:** O(n) time, O(n) space.

**Pattern takeaway:** Remove locally unfavorable elements while respecting global constraints, such as removal budgets or required character frequencies. Related: Remove Duplicate Letters (316), Smallest Subsequence of Distinct Characters (1081), Most Competitive Subsequence (1673).

## 22. Pattern 16: Trapping Rain Water

#### Example: Trapping Rain Water (42)

```python
Input:  [0, 3, 0, 2, 0, 4]
Output: 7
```

![Figure 15](images/Stack_and_Monotonic_Stack_Python_Guide/figure-15.png)

**Figure 15.** Water collects in three positions with depths 3, 1, and 3, for seven units in total.

Maintain a decreasing stack of indices. When a higher bar arrives, a lower bar may become the bottom of a water-filled region. The left wall is the remaining stack top, the bottom is the popped element, and the right wall is the current element.

**width = right - left - 1 height = min(h[left], h[right]) - h[bottom]**

```python
def trap(height):
    stack = []
    water = 0
    for right in range(len(height)):
        while stack and height[stack[-1]] < height[right]:
            bottom = stack.pop()
            if not stack:
                break
            left = stack[-1]
            width = right - left - 1
            bounded_height = (
                min(height[left], height[right])
                - height[bottom]
            )
            water += width * bounded_height
        stack.append(right)
    return water
```

**Complexity:** O(n) time, O(n) space. Two pointers also solve this in O(n) time and O(1) auxiliary space, but the stack method illustrates processing enclosed regions.

**PART D / MASTER TEMPLATES AND PROBLEM-SOLVING STRATEGY**

## 23. Universal Monotonic Stack templates

#### Template 1: Next greater/smaller

```python
def solve(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and condition(nums[stack[-1]], nums[i]):
            j = stack.pop()
            # Resolve the popped element
            ans[j] = nums[i]
        stack.append(i)
    return ans
```

|**Requirement**|**Condition**|
|---|---|
|Next greater|top < current|
|Next smaller|top > current|
|Next greater or equal|top <= current|
|Next smaller or equal|top >= current|

#### Template 2: Previous greater/smaller

```python
def solve(nums):
    n = len(nums)
    ans = [-1] * n
    stack = []
    for i in range(n):
        while stack and condition(nums[stack[-1]], nums[i]):
            stack.pop()
        if stack:
            ans[i] = nums[stack[-1]]
        stack.append(i)
    return ans
```

|**Requirement**|**Condition**|
|---|---|
|Previous greater|top <= current|
|Previous smaller|top >= current|
|Previous greater or equal|top < current|
|Previous smaller or equal|top > current|

In these templates, condition is a placeholder for the required comparison.

#### Template 3: Reusable generic nearest-element function

Combine all eight strict and non-strict variants in one revision function. It returns indices and uses Framework B, scanning from the appropriate direction.

```python
def nearest_indices(nums, direction="next",
                    relation="greater", strict=True):
    if direction not in ("next", "previous"):
        raise ValueError("Invalid direction")
    if relation not in ("greater", "smaller"):
        raise ValueError("Invalid relation")
    n = len(nums)
    ans = [-1] * n
    stack = []
    indices = (
        range(n - 1, -1, -1)
        if direction == "next"
        else range(n)
    )
    def valid(candidate, current):
        if relation == "greater":
            return (candidate > current if strict
                    else candidate >= current)
        return (candidate < current if strict
                else candidate <= current)
    for i in indices:
        while stack and not valid(nums[stack[-1]], nums[i]):
            stack.pop()
        if stack:
            ans[i] = stack[-1]
        stack.append(i)
    return ans
```

#### Usage

```python
nums = [2, 1, 5, 3, 4]
print(nearest_indices(nums, "next", "greater"))
# [2, 2, -1, 4, -1]
print(nearest_indices(nums, "previous", "smaller"))
# [-1, -1, 1, 1, 3]
indices = nearest_indices(nums)
values = [nums[j] if j != -1 else None for j in indices]
```

Use None for missing values to avoid ambiguity if -1 appears in the array. Prefer simpler problem-specific templates for interviews; the generic version is a learning and revision tool.

## 24. How to decide which Stack pattern to use

![Figure 16](images/Stack_and_Monotonic_Stack_Python_Guide/figure-16.png)

**Figure 16.** A decision tree that maps common problem clues to matching, simulation, nearest-element, boundary, contribution, or greedy patterns.

Ask five questions: (1) Greater or smaller? (2) Left or right? (3) Do equal values qualify? (4) Store values, indices or aggregated information? (5) Calculate during popping or after popping? The answers identify the appropriate template.

## 25. Why Monotonic Stack is O(n), not O(n²)

```python
for i in range(n):
    while stack and condition:
        stack.pop()
    stack.append(i)
```

A nested while loop looks quadratic, but each element is pushed at most once and popped at most once. Removed elements cannot be popped again. Total pushes ≤ n, total pops ≤ n, and T(n) = O(n + n) = O(n).

![Figure 17](images/Stack_and_Monotonic_Stack_Python_Guide/figure-17.png)

**Figure 17.** For [5, 4, 3, 2, 1, 6], the last element triggers five pops and one push. Total operations: six pushes plus five pops = 11.

The final element causes five pops, but none of those elements are processed again. This is **amortized analysis** .

## 26. Common mistakes and pitfalls

**Mistake 1: Using if instead of while**

```python
# Incorrect for general next greater
if stack and nums[stack[-1]] < nums[i]:
    stack.pop()
# Correct
while stack and nums[stack[-1]] < nums[i]:
    stack.pop()
```

One incoming element may resolve several previous elements.

#### Mistake 2: Storing values instead of indices

```python
stack.append(nums[i])  # Fine for value-only queries
stack.append(i)        # Use for distance, width, position
```

Indices provide access to both values and positions.

#### Mistake 3: Ignoring duplicate elements

```python
while stack and nums[stack[-1]] < nums[i]:
    ...
while stack and nums[stack[-1]] <= nums[i]:
    ...
```

The two comparisons are not interchangeable. Always test equal values.

#### Mistake 4: Accessing an empty stack

```python
# Incorrect
while stack[-1] < current:
    stack.pop()
# Correct
while stack and stack[-1] < current:
    stack.pop()
```

Short-circuit evaluation prevents IndexError.

#### Mistake 5: Pushing before resolving the answer

Resolve previous elements or read the candidate answer before pushing the current index. Otherwise it may become its own answer.

**Mistake 6: Incorrect boundary width**

```python
width = right - left      # Incorrect: exclusive boundaries
width = right - left - 1  # Correct
```

#### Mistake 7: Forgetting unresolved elements

Some problems leave unanswered elements as -1 or 0. Others, such as histogram problems, require explicitly processing the remaining stack.

#### Mistake 8: Assuming every greater/smaller query uses a stack

A monotonic stack finds nearest qualifying elements, not the largest value anywhere to the right or the number of greater elements. Those may require suffix maxima, binary indexed trees, sorting, or other techniques.

## 27. Important edge cases

|**Input**|**Tests**|
|---|---|
|[]|Empty input, where permitted|
|[5]|Single element|
|[1, 2, 3, 4]|Increasing order|
|[4, 3, 2, 1]|Decreasing order|
|[2, 2, 2, 2]|Duplicate handling|
|[2, 1, 2]|Repeated boundary values|
|[-3, -1, -2]|Negative numbers|
|[0, 0, 0]|Zero values|
|[5, 1, 2, 3, 6]|Multiple pops|
|[1, 3, 1, 3, 1]|Alternating values|

## 28. Stack vs. Monotonic Stack vs. Other Techniques

|**Technique**|**Best suited for**|**Core behavior**|
|---|---|---|
|Traditional stack|Matching, nesting, cancellation|LIFO|
|Monotonic stack|Nearest greater/smaller, boundaries|Ordered LIFO|
|Queue|BFS, processing in arrival order|FIFO|
|Monotonic deque|Sliding window maximum/minimum|Ordered double-ended queue|
|Two pointers|Pair search, partitioning, some boundaries|Move two positions|
|Prefix sum|Repeated range-sum calculations|Cumulative aggregation|
|Heap|Global smallest/largest, top K|Priority access|
|Hashing|Lookup, frequency, membership|Key-based access|

**Stack vs. deque:** A monotonic stack finds nearest neighbors; a monotonic deque supports window minimum/maximum by also removing expired elements from the front.

##### PART E / PRACTICE ROADMAP

## 29. Pattern-based LeetCode practice problems

Complete the problems in this order. The original interactive progress tracker is represented as a printable checklist: mark each box as you finish.

![Figure 18](images/Stack_and_Monotonic_Stack_Python_Guide/figure-18.png)

**Figure 18.** Printable progress tracker. Shade the bar as you complete the 25 practice problems.

#### Level 1 — Traditional stack

Build LIFO intuition

|**Done**|**No.**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|20|Valid Parentheses|Easy|
|[ ]|1047|Remove All Adjacent Duplicates In String|Easy|
|[ ]|844|Backspace String Compare|Easy|
|[ ]|155|Min Stack|Medium|
|[ ]|150|Evaluate Reverse Polish Notation|Medium|
|[ ]|735|Asteroid Collision|Medium|
|[ ]|394|Decode String|Medium|
|[ ]|71|Simplify Path|Medium|

#### Level 2 — Fundamental monotonic stack

Master ordering, popping, nearest elements

|**Done**|**No.**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|496|Next Greater Element I|Easy|
|[ ]|739|Daily Temperatures|Medium|
|[ ]|503|Next Greater Element II|Medium|
|[ ]|901|Online Stock Span|Medium|
|[ ]|1475|Final Prices With a Special Discount in a Shop|Easy|
|[ ]|1019|Next Greater Node In Linked List|Medium|

#### Level 3 — Greedy monotonic stack

Add optimization constraints

|**Done**|**No.**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|402|Remove K Digits|Medium|
|[ ]|316|Remove Duplicate Letters|Medium|
|[ ]|1673|Find the Most Competitive Subsequence|Medium|
|[ ]|1081|Smallest Subsequence of Distinct Characters|Medium|

#### Level 4 — Advanced boundaries and contribution

Master advanced applications

|**Done**|**No.**|**Problem**|**Difficulty**|
|---|---|---|---|
|[ ]|907|Sum of Subarray Minimums|Medium|
|[ ]|2104|Sum of Subarray Ranges|Medium|
|[ ]|456|132 Pattern|Medium|
|[ ]|84|Largest Rectangle in Histogram|Hard|
|[ ]|42|Trapping Rain Water|Hard|
|[ ]|85|Maximal Rectangle|Hard|
|[ ]|1856|Maximum Subarray Min-Product|Medium|

## 30. Suggested 7-day study plan

|**Day**|**Focus**|**Problems**|
|---|---|---|
|1|Matching, cancellation, auxiliary stack|20, 1047, 155|
|2|Simulation and expression evaluation|735, 150, 394|
|3|Next/previous greater and smaller|496, 739, 1475|
|4|Circular arrays and spans|503, 901, 1019|
|5|Greedy monotonic stack|402, 316, 1673|
|6|Boundaries and rectangles|84, 42, 85|
|7|Contribution technique and revision|907, 2104, 1856|

For each problem, identify the pattern, derive brute force, optimize using a stack, dry run the optimized solution, and explain time and space complexity.

## 31. Pattern recognition quiz

Choose the best technique before writing code. Check your answers against the answer key on the following page.

###### 1. Find the number of days until a warmer temperature.

- [ ] A. Sliding window    [ ] B. Next greater element

- [ ] C. Prefix sum    [ ] D. Previous smaller element

###### 2. Find the nearest strictly smaller element to the left.

- [ ] A. Next smaller element    [ ] B. Decreasing stack

- [ ] C. Increasing stack with top >= current popping    [ ] D. Hashing

**3. Remove exactly k digits to obtain the smallest possible number.**

- [ ] A. Matching stack    [ ] B. Greedy monotonic stack

- [ ] C. Binary search    [ ] D. Prefix sum

###### 4. Find the largest rectangle in a histogram.

- [ ] A. Frequency hashing    [ ] B. Fixed sliding window

- [ ] C. Expression stack    [ ] D. Monotonic boundary detection

**5. Calculate the sum of minimum values of all subarrays.**

- [ ] A. Contribution monotonic stack    [ ] B. Basic prefix sum

- [ ] C. Matching stack    [ ] D. BFS

**6. Find the maximum value in every window of size k.**

- [ ] A. Traditional stack    [ ] B. Monotonic stack

- [ ] C. Monotonic deque    [ ] D. Matching stack

###### 7. Which comparison resolves strictly next greater on pop?

- [ ] A. top <= current    [ ] B. top > current

- [ ] C. top < current    [ ] D. top >= current

###### 8. Why does monotonic stack usually take O(n) time?

- [ ] A. Stack has at most one element    [ ] B. Each element is pushed and popped at most once

- [ ] C. While loop runs exactly once    [ ] D. Python sorts the stack automatically

#### Quiz answer key

|**Question**|**Answer**|**Explanation**|
|---|---|---|
|1|B|Use a decreasing stack of indices; calculate i - j when popped.|
|2|C|Remove larger and equal candidates; read the remaining top.|
|3|B|Remove unfavorable larger digits while respecting the budget.|
|4|D|Calculate how far each bar extends before a smaller height limits it.|
|5|A|Count the subarrays assigned to each element as their minimum.|
|6|C|Remove expired indices at the front and dominated candidates at the back.|
|7|C|Only a strictly greater current value resolves the waiting element.|
|8|B|Total push and pop operations are at most 2n.|

Score: ____ / 8

## 32. All patterns at a glance

|**#**|**Pattern**|**Key idea**|**Representative problem**|
|---|---|---|---|
|1|Matching|Match most recent opening|Valid Parentheses|
|2|Cancellation|Remove adjacent elements|Remove Duplicates|
|3|Simulation|Repeated interactions|Asteroid Collision|
|4|Expression|Store operands/operators|Reverse Polish Notation|
|5|Auxiliary stack|Store historical state|Min Stack|
|6|Next greater|Resolve smaller elements|Next Greater Element I|
|7|Next smaller|Resolve larger elements|Final Prices (next smaller or equal)|
|8|Previous greater|Remove smaller candidates|Stock Span|
|9|Previous smaller|Remove larger candidates|Histogram boundaries|
|10|Distance|Calculate index difference|Daily Temperatures|
|11|Circular|Traverse twice using modulo|Next Greater Element II|
|12|Span|Aggregate consecutive elements|Online Stock Span|
|13|Boundary|Compute height and width|Largest Rectangle|
|14|Contribution|Count affected subarrays|Subarray Minimums|
|15|Greedy|Remove unfavorable elements|Remove K Digits|
|16|Enclosed region|Identify left and right walls|Trapping Rain Water|

## 33. Formulas to remember

|**Application**|**Formula**|
|---|---|
|Distance to next element|i - j|
|Span from previous boundary|i - left|
|Exclusive boundary width|right - left - 1|
|Rectangle area|height * width|
|Left endpoint choices|i - left|
|Right endpoint choices|right - i|
|Subarray contribution|value * left_count * right_count|
|Water height|min(left_height, right_height) - bottom_height|
|Circular index|i % n|

## 34. The ultimate template to memorize

```python
stack = []
for i, x in enumerate(nums):
    while stack and condition(nums[stack[-1]], x):
        j = stack.pop()
        # Process the popped element
    # Optionally process the current element
    # using the remaining stack top
    stack.append(i)
```

Almost every monotonic stack problem in this guide can be derived by changing three things: **condition** (which elements are removed), **processing** (what to calculate when popping or peeking), and **storage** (indices, values or tuples).

## 35. Mastery checklist

Mastered: ____ / 15

- [ ] Understand LIFO and standard stack operations.

- [ ] Recognize matching, cancellation, and simulation problems.

- [ ] Understand increasing and decreasing monotonic stacks.

- [ ] Implement Next Greater Element without assistance.

- [ ] Implement Next Smaller Element without assistance.

- [ ] Implement Previous Greater and Previous Smaller Element.

- [ ] Understand strict and non-strict comparisons.

- [ ] Know when to store indices instead of values.

- [ ] Solve Daily Temperatures and Stock Span.

- [ ] Handle circular arrays.

- [ ] Understand the Largest Rectangle in Histogram formula.

- [ ] Understand subarray contribution and duplicate handling.

- [ ] Solve greedy removal problems.

- [ ] Explain amortized O(n) time complexity.

- [ ] Identify when to use a monotonic deque instead of a stack.

## 36. Final mental model

![Figure 19](images/Stack_and_Monotonic_Stack_Python_Guide/figure-19.png)

**Figure 19.** Five complementary mental models, all built on the same last-in, first-out mechanism.

**The most important intuition:** A monotonic stack eliminates elements that no longer need consideration. Once an element is resolved or dominated, it does not need to be examined again.

Master the four fundamental nearest-element patterns first. Then learn distance, span, boundaries, contribution, and greedy optimization. These are not entirely separate algorithms; they are extensions of the same underlying stack mechanism.

The examples assume valid problem inputs unless otherwise specified. The interactive walkthroughs and checklists have been adapted to static, printable formats.
