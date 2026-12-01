# Dynamic Programming

A comprehensive, pattern-based guide to states, recurrences, implementation and interview practice

Learn to recognize dynamic programming problems, derive solutions from first principles, and reuse a consistent set of patterns rather than memorize individual answers.

|**Foundations**|**Pattern library**|**Revision & practice**|
|---|---|---|
|1–4. Concepts and implementations|5. Sixteen DP patterns|6–18. Recognition, derivation,|
|||complexity, templates and practice|

### Pattern library

|**Core patterns**|**Advanced patterns**|
|---|---|
|1. Linear / Fibonacci|9. Palindrome|
|2. Take or Not Take|10. State Machine|
|3. Kadane’s Algorithm|11. Partition|
|4. Grid / Matrix|12. Interval|
|5. 0/1 Knapsack|13. Tree|
|6. Unbounded Knapsack|14. Bitmask|
|7. Subsequence|15. Digit|
|8. Two-String|16. DAG|

Reading order: begin with the foundations, study the pattern library in order, then use the revision sheets, 40-problem roadmap and self-test. All code samples require Python 3.10 or later.

## 1 | What is Dynamic Programming?

**Dynamic programming (DP)** solves a complex problem by breaking it into smaller subproblems, solving each distinct subproblem once, and reusing the result.

Fibonacci: F(n) = F(n−1) + F(n−2), with F(0)=0 and F(1)=1.

### Brute-force recursion

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

![Figure 1](images/Dynamic_Programming_Python_Guide/figure-01.png)

**Figure 1.** Recursive call tree for fib(5). Amber: repeated F(3); blue: repeated F(2). F(3) is computed twice and F(2) three times. Brute force: O(2^n) upper-bound time, O(n) recursion-stack space.

### Memoized DP

```python
from functools import cache
@cache
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

Each distinct state is computed once: O(n) time and O(n) space (standard unit-cost arithmetic). Core idea: solve once, store, reuse.

## 2 | When to use Dynamic Programming

### Overlapping subproblems

The same smaller problems appear repeatedly (Fibonacci, Climbing Stairs, Coin Change, LCS).

### Optimal substructure

An optimal answer can be built using optimal answers to correctly defined smaller problems. For example, making amount 10 with a coin of value 3 reduces to making amount 7. Counting and feasibility problems use an analogous decomposition.

|**Problem signal**|**Potential DP pattern**|
|---|---|
|Maximum profit / minimum cost|Optimization|
|Number of ways|Counting|
|Is it possible?|Boolean|
|Choose or skip|Knapsack / decision|
|Longest subsequence|Sequence|
|Transform strings|String DP|
|Matrix paths|Grid|
|Stock trading|State machine|
|Partition a sequence|Partition|
|Merge or burst elements|Interval|
|Select subset|Bitmask|
|Count numbers with digit restrictions|Digit|

These are clues, not guarantees: greedy, hashing, sliding windows or combinatorics may be more efficient.

## 3 | Five fundamental components

![Figure 2](images/Dynamic_Programming_Python_Guide/figure-02.png)

**Figure 2.** Five components of a dynamic programming solution.

### Example: Climbing Stairs

|**Component**|**Definition**|
|---|---|
|State|dp[i] = number of ways to reach step i|
|Choices|Climb 1 or 2 steps|
|Transition|dp[i] = dp[i-1] + dp[i-2]|
|Base|dp[0] = dp[1] = 1|
|Order|Left to right|
|Answer|dp[n]|

State definition is the most important skill: a precise state usually makes the recurrence easier to derive.

## 4 | Three implementation approaches

### Top-down: memoization

Start at the original problem and recursively solve smaller states, caching each result. Natural for complex recurrences and reachable states only; recursion depth and overhead are limitations.

```python
from functools import cache
def climb_stairs(n):
    @cache
    def dfs(i):
        if i <= 1:
            return 1
        return dfs(i - 1) + dfs(i - 2)
    return dfs(n)
```

```python
@cache
def dfs(state):
    if base_condition:
        return base_value
    return solve_using_smaller_states()
```

### Bottom-up: tabulation

Compute the smallest states first. Iteration avoids recursion depth and often runs faster in Python.

```python
def climb_stairs(n):
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
dp = [0] * (n + 1)
# Initialize base cases
for i in range(...):
    dp[i] = transition
return dp[n]
```

### Space optimization

If only a few prior states are needed, keep them instead of storing the whole table.

```python
def climb_stairs(n):
    prev2 = prev1 = 1
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    return prev1
```

![Figure 3](images/Dynamic_Programming_Python_Guide/figure-03.png)

**Figure 3.** Climbing Stairs walkthrough at i = 4. Blue: previous states; green: current state. Continuing produces 8, 13, 21 and 34.

|**Approach**|**Time**|**Space**|**Difficulty**|
|---|---|---|---|
|Brute recursion|O(2^n)|O(n)|Easy|
|Memoization|O(n)|O(n)|Easy|
|Tabulation|O(n)|O(n)|Medium|
|Space optimized|O(n)|O(1)|Medium|

Recommended order: recursion → memoization → tabulation → space optimization.

## 5 | Master list of DP patterns

|**#**|**Pattern**|**Representative problem**|**Level**|
|---|---|---|---|
|1|Linear / Fibonacci|Climbing Stairs|Beginner|
|2|Take or Not Take|House Robber|Beginner|
|3|Kadane|Maximum Subarray|Beginner|
|4|Grid / Matrix|Unique Paths|Beginner|
|5|0/1 Knapsack|Partition Equal Subset Sum|Intermediate|
|6|Unbounded Knapsack|Coin Change|Intermediate|
|7|Subsequence|Longest Increasing Subsequence|Intermediate|
|8|Two-String|Longest Common Subsequence|Intermediate|
|9|Palindrome|Longest Palindromic Subsequence|Intermediate|
|10|State Machine|Stock trading|Intermediate|
|11|Partition|Word Break|Intermediate|
|12|Interval|Burst Balloons|Advanced|
|13|Tree|House Robber III|Advanced|
|14|Bitmask|Traveling Salesman|Advanced|
|15|Digit|Number of Digit One|Advanced|
|16|DAG|Longest Increasing Path in a Matrix|Advanced|

Categories overlap: a single problem can combine several patterns.

## Pattern 1 | Linear / Fibonacci DP

### Recognition

The current answer depends on a small number of previous positions: stairs, jumps, decoding, tiling.

### Representative problem

Min Cost Climbing Stairs (LC 746): cost = [10, 15, 20]; answer = 15. Start at index 0 or 1; climb one or two steps.

### State and recurrence

dp[i] = minimum cost to reach position i, before paying its cost.

dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2]); dp[0] = dp[1] = 0.

### General counting template

```python
def linear_dp(n):
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

### Python implementation

```python
def minCostClimbingStairs(cost):
    n = len(cost)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = min(dp[i - 1] + cost[i - 1],
                    dp[i - 2] + cost[i - 2])
    return dp[n]
```

Time O(n); space O(n), reducible to O(1).

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|509. Fibonacci Number|Easy|
|70. Climbing Stairs|Easy|
|746. Min Cost Climbing Stairs|Easy|
|1137. N-th Tribonacci Number|Easy|
|91. Decode Ways|Medium|
|790. Domino and Tromino Tiling|Medium|

**Key takeaway:** The current state is determined by a small number of preceding states.

## Pattern 2 | Take or Not Take DP

### Recognition

At every element, select or skip it; constraints may forbid adjacent selections or restrict reward.

### Representative problem

House Robber (LC 198): nums = [2, 7, 9, 3, 1]; maximum = 12.

### State and recurrence

dp[i] = maximum amount from the first i houses.

dp[i] = max(dp[i-1], nums[i-1] + dp[i-2]); take or skip. Base cases: dp[0] = 0, dp[1] = nums[0].

![Figure 4](images/Dynamic_Programming_Python_Guide/figure-04.png)

**Figure 4.** House Robber: choose the non-adjacent houses containing 2, 9 and 1, for a total of 12.

### Memoization

```python
from functools import cache
def rob(nums):
    @cache
    def dfs(i):
        if i >= len(nums):
            return 0
        take = nums[i] + dfs(i + 2)
        skip = dfs(i + 1)
        return max(take, skip)
    return dfs(0)
```

### Space-optimized tabulation

```python
def rob(nums):
    prev2 = prev1 = 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2, prev1 = prev1, curr
    return prev1
```

Time O(n); optimized space O(1).

### Dry run

|**House**|**Take**|**Skip**|**Maximum**|
|---|---|---|---|
|2|2|0|2|
|7|7|2|7|
|9|11|7|11|
|3|10|11|11|
|1|12|11|12|

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|198. House Robber|Medium|
|213. House Robber II|Medium|
|740. Delete and Earn|Medium|
|2140. Solving Questions With Brainpower|Medium|

**Key takeaway:** Evaluate the consequences of taking versus skipping.

## Pattern 3 | Kadane’s Algorithm

### Recognition

Optimal contiguous subarrays or substrings: extend the existing segment or start a new one.

### Representative problem

Maximum Subarray (LC 53): [-2,1,-3,4,-1,2,1,-5,4]; answer = 6.

### State and recurrence

dp[i] = maximum sum of a non-empty subarray ending exactly at index i. dp[i] = max(nums[i], dp[i-1] + nums[i]); answer = max(dp).

![Figure 5](images/Dynamic_Programming_Python_Guide/figure-05.png)

**Figure 5.** Maximum subarray: the highlighted contiguous segment [4, -1, 2, 1] has sum 6.

### Python implementation

```python
def maxSubArray(nums):
    curr = best = nums[0]
    for num in nums[1:]:
        curr = max(num, curr + num)
        best = max(best, curr)
    return best
```

Time O(n); this version uses O(n) auxiliary space due to slicing. To get O(1) space, iterate by index.

```python
def maxSubArray(nums):
    curr = best = nums[0]
    for i in range(1, len(nums)):
        curr = max(nums[i], curr + nums[i])
        best = max(best, curr)
    return best
```

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|53. Maximum Subarray|Medium|
|152. Maximum Product Subarray|Medium|
|918. Maximum Sum Circular Subarray|Medium|
|1186. Maximum Subarray Sum with One Deletion|Medium|

**Key takeaway:** Decide whether to extend the previous solution or restart at the current element.

## Pattern 4 | Grid / Matrix DP

### Recognition

Movement restrictions, path counts, minimum cost, obstacles or rewards in a matrix.

### Representative problem

Unique Paths (LC 62): count routes from top-left to bottom-right in an m × n grid, moving right or down.

### State and recurrence

dp[r][c] = answer for reaching cell (r,c).

dp[r][c] = dp[r-1][c] + dp[r][c-1]; first row and column = 1.

![Figure 6](images/Dynamic_Programming_Python_Guide/figure-06.png)

**Figure 6.** Grid dependencies: the current cell receives contributions from the top and left cells.

### Python implementation

```python
def uniquePaths(m, n):
    dp = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
    return dp[m - 1][n - 1]
```

![Figure 7](images/Dynamic_Programming_Python_Guide/figure-07.png)

**Figure 7.** Unique Paths walkthrough for a 3 × 4 grid: each interior value is the sum of top and left; result = 10. Time and space O(mn).

### Space optimization

```python
def uniquePaths(m, n):
    m, n = max(m, n), min(m, n)
    dp = [1] * n
    for r in range(1, m):
        for c in range(1, n):
            dp[c] += dp[c - 1]
    return dp[-1]
```

Space O(min(m,n)). Before an update, dp[c] is from the previous row; dp[c-1] is from the current row.

|**Objective**|**Transition**|
|---|---|
|Count paths|top + left|
|Minimum path sum|min(top,left) + grid[r][c]|
|Maximum path sum|max(top,left) + grid[r][c]|
|Obstacles|Blocked states = 0 for counting|
|Reachability|top or left (unblocked)|

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|62. Unique Paths|Medium|
|63. Unique Paths II|Medium|
|64. Minimum Path Sum|Medium|
|120. Triangle|Medium|
|221. Maximal Square|Medium|
|931. Minimum Falling Path Sum|Medium|
|174. Dungeon Game|Hard|
|1463. Cherry Pickup II|Hard|

**Key takeaway:** Identify which neighboring states can contribute to the current cell.

## Pattern 5 | 0/1 Knapsack DP

### Recognition

Each item can be used at most once, subject to a capacity, sum or resource constraint.

### Representative problem

Weights = [1,3,4,5], values = [1,4,5,7], capacity = 7. Maximize value.

### State and recurrence

dp[i][w] = maximum value using first i items with capacity w. Skip: dp[i-1][w]. Take if it fits: value + dp[i-1][w-weight]. Use max of both.

![Figure 8](images/Dynamic_Programming_Python_Guide/figure-08.png)

**Figure 8.** Knapsack selection: items 2 and 3 have total weight 7 and value 9.

### Two-dimensional implementation

```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight, value = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if w >= weight:
                dp[i][w] = max(dp[i][w],
                               value + dp[i - 1][w - weight])
    return dp[n][capacity]
```

Time and space O(nW).

### One-dimensional optimization

```python
def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]
```

Time O(nW), space O(W). Iterate backward so dp[w-weight] still refers to the previous item row, avoiding accidental reuse.

![Figure 9](images/Dynamic_Programming_Python_Guide/figure-09.png)

**Figure 9.** One item of weight 2 and value 3, capacity 4. Backward iteration returns 3; forward iteration incorrectly returns 6.

### Variation: Partition Equal Subset Sum (LC 416)

```python
def canPartition(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):
            dp[s] = dp[s] or dp[s - num]
    return dp[target]
```

dp[s] is whether sum s is achievable with processed items. Time O(n × target); space O(target).

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|416. Partition Equal Subset Sum|Medium|
|494. Target Sum|Medium|
|474. Ones and Zeroes|Medium|
|1049. Last Stone Weight II|Medium|
|879. Profitable Schemes|Hard|

**Key takeaway:** Each item is usable once; compressed capacity DP iterates backward.

## Pattern 6 | Unbounded Knapsack / Coin Change

### Recognition

Items or choices can be reused unlimited times: denominations, rod cutting, target construction.

### Representative problem

Coin Change (LC 322): coins = [1,2,5], amount = 11. Minimum = 3.

### State and recurrence

dp[a] = minimum coins to make amount a.

dp[a] = min(dp[a-c] + 1) over coins c <= a. Base dp[0]=0; other states infinity.

### Python implementation

```python
def coinChange(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1
```

Time O(n × amount) for n coin types; space O(amount).

![Figure 10](images/Dynamic_Programming_Python_Guide/figure-10.png)

**Figure 10.** Coin Change example: one optimal combination is 5 + 5 + 1.

### Variation: Coin Change II (LC 518)

```python
def change(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]
```

Count combinations rather than minimize coins.

### Combinations vs permutations

```python
# Combinations: order does not matter
for coin in coins:
    for a in range(coin, amount + 1):
        dp[a] += dp[a - coin]
# Permutations: order matters
for a in range(1, amount + 1):
    for coin in coins:
        if a >= coin:
            dp[a] += dp[a - coin]
```

|**Combinations (3)**|**Ordered sequences (5)**|
|---|---|
|1+1+1+1|1+1+1+1|
|1+1+2|1+1+2|
|2+2|1+2+1|
||2+1+1|
||2+2|

Example: distinct positive coins [1,2], target 4.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|322. Coin Change|Medium|
|518. Coin Change II|Medium|
|279. Perfect Squares|Medium|
|377. Combination Sum IV|Medium|
|1449. Form Largest Integer With Digits That Add up to Target|Hard|

**Key takeaway:** Unlimited reuse permits forward iteration in compressed knapsack DP.

## Pattern 7 | Subsequence DP

### Recognition

Elements preserve relative order but need not be contiguous.

### Representative problem

Longest Increasing Subsequence (LC 300): [10,9,2,5,3,7,101,18]; answer 4 (e.g. [2,3,7,18]).

### State and recurrence

dp[i] = longest strictly increasing subsequence ending at i. dp[i] = max(1, dp[j]+1 for j < i with nums[j] < nums[i]).

![Figure 11](images/Dynamic_Programming_Python_Guide/figure-11.png)

**Figure 11.** Subarray vs subsequence. A subarray is contiguous; a subsequence may skip elements but preserves order.

### Quadratic implementation

```python
def lengthOfLIS(nums):
    if not nums:
        return 0
    n = len(nums)
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
```

Time O(n²); space O(n).

![Figure 12](images/Dynamic_Programming_Python_Guide/figure-12.png)

**Figure 12.** LIS dry run: the maximum DP value is 4, and one increasing subsequence is [2,3,7,18].

### Binary-search optimization

```python
from bisect import bisect_left
def lengthOfLIS(nums):
    tails = []
    for num in nums:
        i = bisect_left(tails, num)
        if i == len(tails):
            tails.append(num)
        else:
            tails[i] = num
    return len(tails)
```

tails[k] is the smallest possible ending value of an increasing subsequence of length k+1. The array itself need not be a valid subsequence. Time O(n log n); space O(n).

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|300. Longest Increasing Subsequence|Medium|
|673. Number of Longest Increasing Subsequence|Medium|
|368. Largest Divisible Subset|Medium|
|1027. Longest Arithmetic Subsequence|Medium|
|354. Russian Doll Envelopes|Hard|

**Key takeaway:** Use the optimal subsequence ending at a specific index; examine valid prior elements.

## Pattern 8 | Two-String DP

### Recognition

Compare, match, transform or align two strings or sequences.

### Representative problem

Longest Common Subsequence (LC 1143): text1 = "abcde", text2 = "ace"; answer = 3.

### State and recurrence

dp[i][j] = LCS length of text1[:i] and text2[:j].

If characters match: 1 + dp[i-1][j-1]. Otherwise: max(dp[i-1][j], dp[i][j-1]). Empty prefixes = 0.

### Python implementation

```python
def longestCommonSubsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]
```

![Figure 13](images/Dynamic_Programming_Python_Guide/figure-13.png)

**Figure 13.** Completed LCS table for abcde and ace. Green cells are character matches; the bottom-right state is 3. Time and space O(mn); space can be reduced to O(min(m,n)) when only the length is needed.

### Variation: Edit Distance (LC 72)

Minimum insertions, deletions and replacements to transform one string into another.

```python
def minDistance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Delete
                    dp[i][j - 1],      # Insert
                    dp[i - 1][j - 1])  # Replace
    return dp[m][n]
```

![Figure 14](images/Dynamic_Programming_Python_Guide/figure-14.png)

**Figure 14.** Edit distance: a mismatch is handled by one plus the minimum of replace, delete and insert transitions.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|1143. Longest Common Subsequence|Medium|
|583. Delete Operation for Two Strings|Medium|
|712. Minimum ASCII Delete Sum for Two Strings|Medium|
|72. Edit Distance|Medium|
|97. Interleaving String|Medium|
|115. Distinct Subsequences|Hard|
|44. Wildcard Matching|Hard|
|10. Regular Expression Matching|Hard|

**Key takeaway:** Define the state using prefixes of both strings; decide how their current characters interact.

## Pattern 9 | Palindrome DP

### Recognition

Palindromic substrings, subsequences, or minimum operations to make a palindrome.

### Representative problem

Longest Palindromic Subsequence (LC 516): s = "bbbab"; answer 4 ("bbbb").

### State and recurrence

dp[l][r] = longest palindromic subsequence inside inclusive interval s[l:r+1].

If endpoints match: 2 + dp[l+1][r-1]. Else: max(dp[l+1][r], dp[l][r-1]). Single char = 1, empty interval = 0.

### Python implementation

```python
def longestPalindromeSubseq(s):
    n = len(s)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for l in range(n - 1, -1, -1):
        dp[l][l] = 1
        for r in range(l + 1, n):
            if s[l] == s[r]:
                dp[l][r] = 2 + dp[l + 1][r - 1]
            else:
                dp[l][r] = max(dp[l + 1][r], dp[l][r - 1])
    return dp[0][n - 1]
```

![Figure 15](images/Dynamic_Programming_Python_Guide/figure-15.png)

**Figure 15.** Palindrome interval filling order: solve smaller intervals first; the diagonal is 1, and the top-right answer is 4. Time O(n²); space O(n²).

### Palindromic substring variation

```python
def countSubstrings(s):
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    count = 0
    for l in range(n - 1, -1, -1):
        for r in range(l, n):
            if s[l] == s[r] and (
                r - l <= 1 or dp[l + 1][r - 1]
            ):
                dp[l][r] = True
                count += 1
    return count
```

For many substring variants, expand-around-center also takes O(n²) time and only O(1) auxiliary space.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|5. Longest Palindromic Substring|Medium|
|647. Palindromic Substrings|Medium|
|516. Longest Palindromic Subsequence|Medium|
|1312. Minimum Insertion Steps to Make a String Palindrome|Hard|
|132. Palindrome Partitioning II|Hard|

**Key takeaway:** Compare endpoints and use previously solved inner intervals.

## Pattern 10 | State Machine DP

### Recognition

Decisions depend on a limited number of operating states, e.g. holding, resting, cooldown, transaction limits.

### Representative problem

Best Time to Buy and Sell Stock II (LC 122): unlimited transactions, hold at most one share.

### State and recurrence

hold = max profit ending today with a share; cash = max profit ending today without one.

hold[i] = max(hold[i-1], cash[i-1] - price); cash[i] = max(cash[i-1], hold[i-1] + price).

![Figure 16](images/Dynamic_Programming_Python_Guide/figure-16.png)

**Figure 16.** State machine transitions: buy from cash, sell from hold, or remain in the same state.

### Python implementation

```python
def maxProfit(prices):
    hold = float("-inf")
    cash = 0
    for price in prices:
        hold, cash = (
            max(hold, cash - price),
            max(cash, hold + price)
        )
    return cash
```

Simultaneous assignment uses the previous day’s state. Time O(n), space O(1).

### Variation: Best Time to Buy and Sell Stock with Cooldown (LC 309)

```python
def maxProfit(prices):
    hold = float("-inf")
    sold = float("-inf")
    rest = 0
    for price in prices:
        hold, sold, rest = (
            max(hold, rest - price),
            hold + price,
            max(rest, sold)
        )
    return max(sold, rest)
```

Buying is allowed only from the previous rest state, enforcing the cooldown. Some simpler stock problems have optimal greedy solutions.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|122. Best Time to Buy and Sell Stock II|Medium|
|309. Best Time to Buy and Sell Stock with Cooldown|Medium|
|714. Best Time to Buy and Sell Stock with Transaction Fee|Medium|
|123. Best Time to Buy and Sell Stock III|Hard|
|188. Best Time to Buy and Sell Stock IV|Hard|
|552. Student Attendance Record II|Hard|

**Key takeaway:** Model valid states and their allowed transitions.

## Pattern 11 | Partition DP

### Recognition

Divide a string or array into valid segments; minimize, maximize, count or determine feasibility.

### Representative problem

Word Break (LC 139): s = "leetcode", dictionary = ["leet","code"]; True.

### State and recurrence

dp[i] = whether s[:i] can be segmented into valid words.

For every j < i, dp[i] is true if dp[j] is true and s[j:i] is in the dictionary. Base dp[0] = True.

![Figure 17](images/Dynamic_Programming_Python_Guide/figure-17.png)

**Figure 17.** Word Break: both contiguous partitions appear in the dictionary.

### Python implementation

```python
def wordBreak(s, wordDict):
    words = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]
```

O(n²) candidate transitions; Python slicing and hashing may cost O(n) each, so worst-case O(n³) time. DP space O(n), excluding dictionary and temporary substrings.

### Generic partition minimization template

```python
dp = [float("inf")] * (n + 1)
dp[0] = 0
for end in range(1, n + 1):
    for start in range(end):
        if is_valid(start, end):
            dp[end] = min(dp[end], dp[start] +
                          partition_cost(start, end))
```

For counting, sum the contributions with dp[0] = 1. For feasibility use booleans.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|139. Word Break|Medium|
|1043. Partition Array for Maximum Sum|Medium|
|2369. Check if There is a Valid Partition For The Array|Medium|
|132. Palindrome Partitioning II|Hard|
|410. Split Array Largest Sum|Hard|

**Key takeaway:** Try boundaries of the final segment, combining it with the solution to the preceding prefix.

## Pattern 12 | Interval / Range DP

### Recognition

Operations inside contiguous intervals, especially when operation order affects reward or cost: merging, bursting, cutting, parenthesizing.

### Representative problem

Burst Balloons (LC 312): nums = [3,1,5,8]; answer = 167. Choose which balloon is burst last in a subinterval, when its neighbors are known.

### State and recurrence

dp[l][r] = optimal answer for interval l through r.

A split often combines dp[l][k] + dp[k+1][r] + cost(l,k,r); if k is the final action, use intervals excluding k.

![Figure 18](images/Dynamic_Programming_Python_Guide/figure-18.png)

**Figure 18.** Interval DP: combine independent smaller intervals on either side of a split or final action.

### Python implementation

```python
def maxCoins(nums):
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0] * n for _ in range(n)]
    for length in range(1, n - 1):
        for l in range(1, n - length):
            r = l + length - 1
            for k in range(l, r + 1):
                coins = nums[l - 1] * nums[k] * nums[r + 1]
                dp[l][r] = max(dp[l][r], dp[l][k - 1]
                               + coins + dp[k + 1][r])
    return dp[1][n - 2]
```

Time O(n³); space O(n²).

### General interval DP template

```python
dp = [[0] * n for _ in range(n)]
# Initialize single-element intervals
for length in range(2, n + 1):
    for l in range(n - length + 1):
        r = l + length - 1
        dp[l][r] = float("inf")
        for k in range(l, r):
            dp[l][r] = min(dp[l][r], dp[l][k]
                           + dp[k + 1][r] + cost(l, k, r))
return dp[0][n - 1]
```

Generic minimization for two non-empty intervals.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|516. Longest Palindromic Subsequence|Medium|
|375. Guess Number Higher or Lower II|Medium|
|1039. Minimum Score Triangulation of Polygon|Medium|
|312. Burst Balloons|Hard|
|1547. Minimum Cost to Cut a Stick|Hard|
|664. Strange Printer|Hard|
|1000. Minimum Cost to Merge Stones|Hard|

**Key takeaway:** Solve smaller intervals first, then try valid splits or identify the final operation.

## Pattern 13 | Tree DP

### Recognition

Optimization or counting on trees where the answer at a node depends on child subtrees; typically postorder DFS.

### Representative problem

House Robber III (LC 337): maximize value without selecting directly connected nodes.

### State and recurrence

For each node return (take, skip), the best reward when the node is selected or not.

take = node.val + left.skip + right.skip; skip = max(left.take,left.skip) + max(right.take,right.skip).

![Figure 19](images/Dynamic_Programming_Python_Guide/figure-19.png)

**Figure 19.** Tree DP: selecting the root and two grandchildren gives an optimal total of 7.

### Python implementation

```python
def rob(root):
    def dfs(node):
        if not node:
            return 0, 0
        left_take, left_skip = dfs(node.left)
        right_take, right_skip = dfs(node.right)
        take = node.val + left_skip + right_skip
        skip = max(left_take, left_skip) + max(right_take, right_skip)
        return take, skip
    return max(dfs(root))
```

Time O(n); space O(h) for tree height h. Explicit memoization is unnecessary because each subtree is visited once and both states are returned together.

### General tree DP template

```python
def dfs(node, parent):
    state = initialize(node)
    for child in graph[node]:
        if child == parent:
            continue
        child_state = dfs(child, node)
        state = merge(state, child_state)
    return state
```

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|543. Diameter of Binary Tree|Easy|
|337. House Robber III|Medium|
|1372. Longest ZigZag Path in a Binary Tree|Medium|
|124. Binary Tree Maximum Path Sum|Hard|
|968. Binary Tree Cameras|Hard|
|834. Sum of Distances in Tree|Hard|

**Key takeaway:** Solve child subtrees first; return precisely the information the parent needs.

## Pattern 14 | Bitmask DP

### Recognition

Track which elements have been selected or visited, not just their count. Often feasible for n around 15–20, depending on transition cost.

### Representative problem

Traveling Salesman: visit every city exactly once and return to city 0, minimizing travel cost.

### State and recurrence

dfs(mask,u) = minimum additional cost to visit all unvisited cities and return to 0, currently at city u.

Try every unvisited v: dist[u][v] + dfs(mask | (1 << v), v). When full, return dist[u][0].

![Figure 20](images/Dynamic_Programming_Python_Guide/figure-20.png)

**Figure 20.** Bitmask representation: bits 0 and 2 are set, encoding the subset {A, C}.

|**Operation**|**Python**|
|---|---|
|Check item i|mask & (1 << i)|
|Add item i|mask \| (1 << i)|
|Remove item i|mask & ~(1 << i)|
|Toggle item i|mask ^ (1 << i)|
|Count selected|mask.bit_count() (Python 3.10+)|
|All selected|(1 << n) - 1|
|Number of subsets|1 << n|

### Python implementation

```python
from functools import cache
def tsp(dist):
    n = len(dist)
    full_mask = (1 << n) - 1
    @cache
    def dfs(mask, u):
        if mask == full_mask:
            return dist[u][0]
        ans = float("inf")
        for v in range(n):
            if not (mask & (1 << v)):
                new_mask = mask | (1 << v)
                ans = min(ans, dist[u][v] + dfs(new_mask, v))
        return ans
    return dfs(1, 0)
```

Assumes a non-empty distance matrix. Time O(n² × 2^n); space O(n × 2^n).

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|464. Can I Win|Medium|
|526. Beautiful Arrangement|Medium|
|698. Partition to K Equal Sum Subsets|Medium|
|847. Shortest Path Visiting All Nodes|Hard|
|1125. Smallest Sufficient Team|Hard|
|1799. Maximize Score After N Operations|Hard|

Some examples combine bitmasks with BFS, backtracking or game theory.

**Key takeaway:** Use a bitmask when identity of selected elements affects future decisions.

## Pattern 15 | Digit DP

### Recognition

Count integers in a large range with digit restrictions: unique digits, digit sum, forbidden patterns.

### Representative problem

Count numbers from 0 to n whose digit sum equals target. Example: n=20, target=2 → 3 (2, 11, 20).

### State and recurrence

dfs(pos, tight, started, extra_state); in this example extra_state is remaining sum, and started is unnecessary.

Choose each allowed digit and subtract it from remaining; tight stays true only if chosen digit equals the bound digit and tight was already true.

|**Parameter**|**Meaning**|
|---|---|
|pos|Current digit position|
|tight|Prefix still equals upper-bound prefix|
|started|A nonzero leading digit has been placed|
|extra_state|Digit sum, previous digit, used-digit mask, etc.|

![Figure 21](images/Dynamic_Programming_Python_Guide/figure-21.png)

**Figure 21.** Tight constraint for upper bound 527. Once a smaller digit is selected, later digits may range from 0 to 9.

### Python implementation

```python
from functools import cache
def count_digit_sum(n, target):
    if n < 0 or target < 0:
        return 0
    digits = list(map(int, str(n)))
    @cache
    def dfs(pos, tight, remaining):
        if remaining < 0:
            return 0
        if pos == len(digits):
            return int(remaining == 0)
        limit = digits[pos] if tight else 9
        ans = 0
        for digit in range(min(limit, remaining) + 1):
            ans += dfs(pos + 1, tight and digit == digits[pos],
                       remaining - digit)
        return ans
    return dfs(0, True, target)
```

Leading zeros do not change the digit sum, so started is unnecessary here.

```python
answer = (count_digit_sum(R, target)
          - count_digit_sum(L - 1, target))
```

Range [L,R] is handled by prefix subtraction. Time O(D × (S+1) × 10), space O(D × (S+1)), for D digits and target S.

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|357. Count Numbers with Unique Digits|Medium|
|2376. Count Special Integers|Hard|
|233. Number of Digit One|Hard|
|600. Non-negative Integers without Consecutive Ones|Hard|
|1012. Numbers With Repeated Digits|Hard|
|2719. Count of Integers|Hard|

**Key takeaway:** Convert a large numeric search space into digit-level decisions.

## Pattern 16 | DAG DP

### Recognition

Subproblems form a directed acyclic dependency graph: longest paths, scheduling, increasing paths.

### Representative problem

Longest Increasing Path in a Matrix (LC 329): move in four directions, but only to a strictly larger value. Strict increase prevents cycles.

### State and recurrence

dfs(r,c) = length of longest increasing path starting at (r,c).

Return 1 + max(dfs(nr,nc)) over larger neighbors, or 1 when none exist. Answer = max over all cells.

![Figure 22](images/Dynamic_Programming_Python_Guide/figure-22.png)

**Figure 22.** DAG longest paths measured in vertices. Shared state E is evaluated only once; each parent uses its outgoing neighbors.

### Python implementation

```python
from functools import cache
def longestIncreasingPath(matrix):
    if not matrix or not matrix[0]:
        return 0
    m, n = len(matrix), len(matrix[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    @cache
    def dfs(r, c):
        best = 1
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < m and 0 <= nc < n
                    and matrix[nr][nc] > matrix[r][c]):
                best = max(best, 1 + dfs(nr, nc))
        return best
    return max(dfs(r, c) for r in range(m) for c in range(n))
```

Time and space O(mn). Topological ordering avoids Python recursion-depth limits for large matrices.

### General DAG template

```python
from functools import cache
@cache
def dfs(node):
    best = 1
    for neighbor in graph[node]:
        best = max(best, 1 + dfs(neighbor))
    return best
```

### Practice problems

|**LeetCode problem**|**Difficulty**|
|---|---|
|1857. Largest Color Value in a Directed Graph|Hard|
|329. Longest Increasing Path in a Matrix|Hard|
|2050. Parallel Courses III|Hard|
|2328. Number of Increasing Paths in a Grid|Hard|

**Key takeaway:** Evaluate dependencies first with memoized DFS or topological sorting.

## 6 | Pattern recognition cheat sheet

|**If the problem involves...**|**Think of...**|**Typical state**|
|---|---|---|
|Previous 1–2 positions|Linear DP|dp[i]|
|Selecting or skipping|Take or Not Take|dp[i]|
|Optimal contiguous subarray|Kadane|dp[i]|
|Matrix paths|Grid|dp[r][c]|
|Items usable once|0/1 Knapsack|dp[i][w]|
|Items reusable|Unbounded Knapsack|dp[w]|
|Ordered non-contiguous elements|Subsequence|dp[i]|
|Comparing strings|Two-String|dp[i][j]|
|Matching endpoints|Palindrome|dp[l][r]|
|Holding, resting, buying, selling|State Machine|dp[i][state]|
|Dividing into valid segments|Partition|dp[i]|
|Combining intervals|Interval|dp[l][r]|
|Parent-child dependencies|Tree|dp[node][state]|
|Tracking selected elements|Bitmask|dp[mask][i]|
|Counting integers by digits|Digit|dp[pos][tight][...]|
|Acyclic graph dependencies|DAG|dp[node]|

### Pattern recognition decision tree

![Figure 23](images/Dynamic_Programming_Python_Guide/figure-23.png)

**Figure 23.** Recognition heuristic: follow the matching problem structure. More than one pattern may apply; consider other techniques if DP is unsuitable.

## 7 | Derive a DP solution from scratch

**Step 1. Identify the objective**

|**Objective**|**Operation**|
|---|---|
|Maximum|max()|
|Minimum|min()|
|Number of ways|sum()|
|Is it possible?|or|
|Must all conditions hold?|and|

### Step 2. Identify available choices

Can you take or skip, move to neighboring cells, match or skip characters, split at boundaries, or transition between states?

### Step 3. Write brute-force recursion

Example: minimum coins, assuming positive denominations.

```python
def dfs(amount):
    if amount == 0:
        return 0
    if amount < 0:
        return float("inf")
    best = float("inf")
    for coin in coins:
        best = min(best, 1 + dfs(amount - coin))
    return best
```

### Step 4. Identify the minimal sufficient state

Ask what information from the past determines valid future choices. For Coin Change use dfs(amount); for Knapsack use dfs(index, remaining_capacity); for limited stock trading use dfs(day, holding, transactions_remaining).

### Step 5. Memoize the recursion

```python
from functools import cache
def coinChange(coins, amount):
    @cache
    def dfs(a):
        if a == 0:
            return 0
        if a < 0:
            return float("inf")
        best = float("inf")
        for coin in coins:
            best = min(best, 1 + dfs(a - coin))
        return best
    ans = dfs(amount)
    return ans if ans != float("inf") else -1
```

### Step 6. Convert to tabulation

Compute all required dependencies first.

```python
def coinChange(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if a >= coin:
                dp[a] = min(dp[a], 1 + dp[a - coin])
    return dp[amount] if dp[amount] != float("inf") else -1
```

### Step 7. Optimize space if possible

If a state only needs a previous row or small number of prior values, compress memory after verifying correctness. Incorrect iteration order can introduce subtle bugs.

## 8 | DP initialization rules

|**Problem type**|**Default state**|**Typical base case**|
|---|---|---|
|Counting ways|0|1|
|Minimum cost|float("inf")|0|
|Maximum reward / impossible states|float("-inf")|0|
|Boolean reachability|False|True|
|Non-empty subsequence length|1|Single element = 1|
|Longest common subsequence|0|Empty prefix = 0|
|Optional selection / max reward|0|0|

These are common defaults, not universal rules. Initialization must match the meaning of the state.

### Why dp[0] = 1 for counting?

There is exactly one way to create an empty selection: choose nothing. Starting with 0 prevents all subsequent counts from being constructed.

```python
dp[0] = 1
```

### Why infinity for minimization?

Infinity denotes an unreachable state; zero would falsely imply every amount has zero cost.

```python
dp = [float("inf")] * (target + 1)
dp[0] = 0
```

## 9 | DP loop ordering

|**Pattern**|**Iteration order**|
|---|---|
|Prefix DP|Left to right|
|Suffix DP|Right to left|
|Compressed 0/1 Knapsack|Capacity backward|
|Compressed Unbounded Knapsack|Capacity forward|
|Coin combinations|Coins outer; amounts inner|
|Coin permutations|Amounts outer; coins inner|
|Grid DP|Valid movement dependency order|
|LCS / Edit Distance|Increasing prefix lengths|
|Palindrome DP|Shorter intervals first|
|Interval DP|Increasing interval length|
|Tree DP|Postorder DFS|
|DAG DP|Dependency-first topological order|
|Bitmask DP|Smaller masks first; reversed for TSP’s remaining-cost dfs (p. 26)|

**Golden rule:** compute every state after the states on which it depends.

## 10 | Time and space complexity

**Time = number of states × work per state.** DP space = O(number of stored states), with extra memory for recursion, input copies and reconstruction.

|**Pattern**|**States**|**Work/state**|**Time**|
|---|---|---|---|
|Fibonacci|n|O(1)|O(n)|
|House Robber|n|O(1)|O(n)|
|Grid|m × n|O(1)|O(mn)|
|0/1 Knapsack|n × W|O(1)|O(nW)|
|Coin Change|A|O(n)|O(nA)|
|LIS|n|O(n)|O(n²)|
|LCS|m × n|O(1)|O(mn)|
|Interval|n²|O(n)|O(n³)|
|Binary Tree|n|O(1)|O(n)|
|Traveling Salesman|n × 2^n|O(n)|O(n²2^n)|

### Input constraints and growth rates

![Figure 24](images/Dynamic_Programming_Python_Guide/figure-24.png)

**Figure 24.** Complexity growth (linear vertical scale). The linear and quadratic curves stay near zero; exponential growth dominates.

|**Input size**|**Complexity worth considering**|
|---|---|
|n ≤ 20|Exponential / Bitmask DP|
|n ≈ 100|O(n³)|
|n ≈ 1,000|O(n²)|
|n ≈ 10,000|O(n log n), O(n), optimized quadratic in limited cases|
|n ≈ 100,000|O(n log n) or O(n)|
|n ≈ 1,000,000|O(n) or better|
|Numeric bound ≈ 10^18|Digit DP / mathematical methods|

Rough guidelines depend on time limits, language, transition work and memory. Knapsack O(nW) is pseudo-polynomial because W is the numeric capacity, not its bit length.

## 11 | Reconstruct the actual DP solution

When an actual path, selected elements or subsequence is required, store parent pointers or backtrack through the full DP table.

**Example: reconstruct LCS**

```python
def getLCS(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    i, j = m, n
    result = []
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            result.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))
getLCS("abcde", "ace")  # "ace"
```

Time and space O(mn). Full tables may be necessary because aggressive compression can discard reconstruction information.

## 12 | DP vs. other techniques

|**Technique**|**Core idea**|**When to use**|
|---|---|---|
|Brute force|Explore every possibility|Small input / derive solutions|
|Recursion|Solve using smaller problems|Recursive structures|
|Backtracking|Explore and undo choices|Enumerate configurations|
|Divide and Conquer|Largely independent subproblems|Merge Sort / Binary Search|
|Greedy|Locally optimal choice|Provably correct local decisions|
|Dynamic Programming|Reuse subproblem results|Counting / optimization / feasibility|
|Sliding Window|Maintain contiguous range|Window constraints|
|Prefix Sum|Precompute cumulative values|Range queries / sums|
|BFS|Level-by-level exploration|Uniform edge shortest path|

### Greedy vs Dynamic Programming: Coin Change

Coins [1,3,4], amount 6. Greedy takes the largest possible coin first; DP evaluates alternatives.

![Figure 25](images/Dynamic_Programming_Python_Guide/figure-25.png)

**Figure 25.** Greedy selects 4+1+1 (not optimal); DP finds 3+3 (optimal). Greedy can be faster, but it requires a proof that local choices produce a globally optimal answer.

## 13 | Common Dynamic Programming mistakes

|**Mistake**|**Correct approach**|
|---|---|
|Starting with an array|Define the state in plain English first|
|Too many state parameters|Keep only information that affects future choices|
|Missing parameters|State must determine every future choice|
|Incorrect base case|Test empty and smallest valid inputs|
|Incorrect loop order|Identify dependencies before writing loops|
|Reusing 0/1 items|Iterate capacity backward|
|Confusing subsequence and subarray|Check contiguity|
|Returning dp[-1] automatically|Check whether final state or global optimum is required|
|Optimizing space too early|Verify the full solution first|
|Deep recursion|Use bottom-up DP when needed|
|Ignoring slicing cost|Include string and list operations in complexity|
|Mixing prefix and index semantics|Use consistent state meaning|

### Python: incorrect 2D initialization

```python
# Wrong: all rows refer to the same list
dp = [[0] * n] * m
# Correct: independent lists
dp = [[0] * n for _ in range(m)]
```

### Python: invalid memoization state

```python
# Wrong: lists are not hashable
@cache
def dfs(nums):
    ...
# Prefer a nested function with hashable state
from functools import cache
def solve(nums):
    @cache
    def dfs(i):
        # Compute the result for index i
        ...
    return dfs(0)
```

Use integer indices, tuples or bitmasks as cache keys. Keep fixed inputs in the closure.

## 14 | Learning roadmap: 40 problems

Study patterns in stages. For every problem, write the state and recurrence before checking a solution. The sequence prioritizes transferable patterns, not exhaustive variants.

![Figure 26](images/Dynamic_Programming_Python_Guide/figure-26.png)

**Figure 26.** Mastery tracker. Record completion for each of the five phases.

**Phase 1 — Fundamentals | ____ / 8**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|[ ]|509. Fibonacci Number|Easy|
|[ ]|70. Climbing Stairs|Easy|
|[ ]|746. Min Cost Climbing Stairs|Easy|
|[ ]|198. House Robber|Medium|
|[ ]|213. House Robber II|Medium|
|[ ]|53. Maximum Subarray|Medium|
|[ ]|152. Maximum Product Subarray|Medium|
|[ ]|91. Decode Ways|Medium|

**Phase 2 — Grid and Knapsack | ____ / 8**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|[ ]|62. Unique Paths|Medium|
|[ ]|63. Unique Paths II|Medium|
|[ ]|64. Minimum Path Sum|Medium|
|[ ]|120. Triangle|Medium|
|[ ]|416. Partition Equal Subset Sum|Medium|
|[ ]|494. Target Sum|Medium|
|[ ]|322. Coin Change|Medium|
|[ ]|518. Coin Change II|Medium|

**Phase 3 — Subsequences and Strings | ____ / 8**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|[ ]|300. Longest Increasing Subsequence|Medium|
|[ ]|673. Number of Longest Increasing Subsequence|Medium|
|[ ]|1143. Longest Common Subsequence|Medium|
|[ ]|72. Edit Distance|Medium|
|[ ]|516. Longest Palindromic Subsequence|Medium|
|[ ]|647. Palindromic Substrings|Medium|
|[ ]|97. Interleaving String|Medium|
|[ ]|115. Distinct Subsequences|Hard|

**Phase 4 — Intermediate Patterns | ____ / 8**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|[ ]|122. Best Time to Buy and Sell Stock II|Medium|
|[ ]|309. Best Time to Buy and Sell Stock with Cooldown|Medium|
|[ ]|714. Best Time to Buy and Sell Stock with Transaction Fee|Medium|
|[ ]|139. Word Break|Medium|
|[ ]|1043. Partition Array for Maximum Sum|Medium|
|[ ]|337. House Robber III|Medium|
|[ ]|124. Binary Tree Maximum Path Sum|Hard|
|[ ]|221. Maximal Square|Medium|

**Phase 5 — Advanced Patterns | ____ / 8**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
|[ ]|1039. Minimum Score Triangulation of Polygon|Medium|
|[ ]|312. Burst Balloons|Hard|
|[ ]|1547. Minimum Cost to Cut a Stick|Hard|
|[ ]|132. Palindrome Partitioning II|Hard|
|[ ]|526. Beautiful Arrangement|Medium|
|[ ]|1125. Smallest Sufficient Team|Hard|
|[ ]|329. Longest Increasing Path in a Matrix|Hard|
|[ ]|2376. Count Special Integers|Hard|

## 15 | Quick revision: Python templates

### 1. Memoization

```python
from functools import cache
@cache
def dfs(state):
    if base_case:
        return base_value
    return combine(dfs(next_state)
                   for next_state in valid_choices)
```

### 2. Linear DP

```python
dp = [0] * (n + 1)
# Base cases
for i in range(1, n + 1):
    dp[i] = transition
return dp[n]
```

### 3. Take or Not Take (no adjacent selections)

```python
@cache
def dfs(i):
    if i >= n:
        return 0
    take = nums[i] + dfs(i + 2)
    skip = dfs(i + 1)
    return max(take, skip)
```

### 4. 0/1 Knapsack

```python
dp = [0] * (capacity + 1)
for weight, value in zip(weights, values):
    for w in range(capacity, weight - 1, -1):
        dp[w] = max(dp[w], dp[w - weight] + value)
```

### 5. Unbounded Knapsack

```python
dp = [0] * (capacity + 1)
for weight, value in zip(weights, values):
    for w in range(weight, capacity + 1):
        dp[w] = max(dp[w], dp[w - weight] + value)
```

Assumes positive weights and optional unused capacity.

### 6. Subsequence DP

```python
dp = [1] * n
for i in range(n):
    for j in range(i):
        if valid(j, i):
            dp[i] = max(dp[i], dp[j] + 1)
```

### 7. Two-String DP (LCS)

```python
dp = [[0] * (n + 1) for _ in range(m + 1)]
for i in range(1, m + 1):
    for j in range(1, n + 1):
        if s1[i - 1] == s2[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
```

### 8. Interval DP

```python
dp = [[0] * n for _ in range(n)]
for length in range(2, n + 1):
    for l in range(n - length + 1):
        r = l + length - 1
        dp[l][r] = float("inf")
        for k in range(l, r):
            dp[l][r] = min(dp[l][r], dp[l][k]
                           + dp[k + 1][r] + cost(l, k, r))
```

These are structural templates, not standalone programs: valid, transition, cost and combine are problem-specific placeholders.

## 16 | Test your pattern recognition

Select one answer per question. Check your choices against the answer key on the next page.

**1. Maximum sum of non-adjacent array elements.**

- [ ] A. Sliding Window    [ ] B. Take or Not Take DP    [ ] C. Interval DP    [ ] D. Digit DP

**2. Determine whether a subset of positive integers sums to a target; use each item once.**

- [ ] A. Unbounded Knapsack    [ ] B. Grid DP    [ ] C. 0/1 Knapsack    [ ] D. Kadane

**3. Count ways to make an amount with unlimited coins, ignoring order.**

- [ ] A. Unbounded Knapsack    [ ] B. 0/1 Knapsack    [ ] C. Tree DP    [ ] D. LIS

**4. Minimum cost of merging adjacent groups when merge order matters.**

- [ ] A. Linear DP    [ ] B. Digit DP    [ ] C. State Machine DP    [ ] D. Interval DP

### 5. Longest sequence shared by two strings preserving order.

- [ ] A. Kadane    [ ] B. Bitmask DP    [ ] C. Two-String DP    [ ] D. Grid BFS

**6. Count integers up to 10^18 with no repeated digits.**

- [ ] A. Digit DP with used-digit mask    [ ] B. Sliding Window    [ ] C. Linear DP over all integers    [ ] D. Tree DP

**7. Maximize stock profit with one-day cooldown after selling.**

- [ ] A. Prefix Sum    [ ] B. 0/1 Knapsack    [ ] C. State Machine DP    [ ] D. Palindrome DP

**8. Visit every city exactly once, then return at minimum cost.**

- [ ] A. Kadane    [ ] B. Bitmask DP    [ ] C. Linear DP    [ ] D. LCS

**Score: _____ / 8**

## 16 | Answer key

|**#**|**Correct pattern**|**Reason**|
|---|---|---|
|1|B. Take or Not Take DP|At each position, select and skip the neighbor, or skip the current element.|
|2|C. 0/1 Knapsack|Items are single-use; the sum is the capacity.|
|3|A. Unbounded Knapsack|Reusable items; coins outer, amounts inner.|
|4|D. Interval DP|Try splits or final merges in contiguous intervals.|
|5|C. Two-String DP|Use prefix lengths of both strings.|
|6|A. Digit DP with used-digit mask|Track upper bound and used digits.|
|7|C. State Machine DP|Track holding, recently sold and resting.|
|8|B. Bitmask DP|The visited subset and current city determine the remaining problem.|

- 8 correct: all patterns identified. 6–7: review missed patterns. Fewer than 6: revisit the recognition cheat sheet.

## 17 | Final interview revision checklist

- [ ]   Identify the objective: count, minimize, maximize or feasibility.

- [ ]   Identify every valid decision at the current state.

- [ ]   Define the DP state in one clear sentence.

- [ ]   Derive the recurrence using smaller states.

- [ ]   Determine base cases and impossible-state values.

- [ ]   Verify that dependencies are acyclic.

- [ ]   Choose memoization or tabulation.

- [ ]   Determine the correct iteration order.

- [ ]   Identify exactly where the final answer is stored.

- [ ]   Calculate number of states and work per state.

- [ ]   Test a small example and edge cases.

- [ ]   Optimize memory or reconstruct the solution if required.

_Completed: _____ / 12._

## 18 | Final summary

![Figure 27](images/Dynamic_Programming_Python_Guide/figure-27.png)

**Figure 27.** The five-step mental model for solving dynamic programming problems. Master Linear DP, Take or Not Take, Grid DP, 0/1 and Unbounded Knapsack, LIS, LCS and State Machine DP first. These are the foundation for advanced patterns.

**DP = Recursion + State Definition + Reusing Subproblem Results.** Do not memorize hundreds of solutions. Learn to define the state, understand choices and derive the recurrence independently.
