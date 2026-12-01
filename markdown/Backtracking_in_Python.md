**P Y T H O N A L G O R I T H M S T U DY S E R I E S**

# Backtracking in Python Complete pattern-based guide

Learn to recognize decision trees, design recursive state, restore choices, and prune invalid branches.

14 core patterns   •   Python implementations   •   Illustrated traces Complexity analysis   •   24 practice problems   •   Revision templates

STUDY REPORT / REFERENCE EDITION

## Contents

1. What is backtracking?
2. When to use backtracking
3. Fundamental template
4. Pattern classification
5. Subsets (include/exclude)
6. Subsets with duplicates
7. Fixed-size combinations
8. Permutations
9. Permutations with duplicates
10. Combination Sum (unlimited reuse)
11. Combination Sum (single use)
12. Multiple choices per position
13. Constraint-based generation
14. String partitioning
15. Grid backtracking
16. Constraint satisfaction
17. Path enumeration
18. Optimization (branch and bound)
19. Pruning
20. Recursion, DFS, and DP
21. Complexity analysis
22. Common mistakes
23. Pattern recognition decision tree
24. Four essential templates
25. Interview problem-solving process
26. Practice problems
27. Seven-day study plan
28. Knowledge check
29. Revision cheat sheet
30. Final takeaways

Reading note: concepts are illustrated with captioned figures, example traces, a printable checklist, and a quiz with answers. Complexity bounds distinguish auxiliary memory from returned output when relevant.

## 01 What is backtracking?

Backtracking systematically explores a search space, usually with recursive depth-first search (DFS). Make a choice, explore its consequences, undo it, then try another choice.

![Figure 1](images/Backtracking_in_Python/figure-01.png)

**Figure 01.** Choose, explore, and restore the previous state before trying another alternative. Record completed solutions as required.

### Example: subsets of [1, 2, 3]

Each number can be included or excluded. The eight leaves represent the eight possible subsets: [], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3].

![Figure 2](images/Backtracking_in_Python/figure-02.png)

**Figure 02.** Binary include/exclude decision tree. Each level decides whether to include the next element; each leaf is one subset.

## 02 When should you use backtracking?

Use backtracking when choices affect future decisions, you can undo decisions, and the constraints allow combinatorial search.

|**Problem wording**|**Likely pattern**|
|---|---|
|All possible solutions|General backtracking|
|Subsets / power set|Include/exclude|
|All permutations|Permutation|
|Choose k elements|Combinations|
|Sum equals target|Combination sum|
|All valid strings|Constrained generation|
|Split into valid parts|Partitioning|
|Place objects under constraints|Constraint satisfaction|
|Word in a grid|Grid backtracking|
|All possible paths|Path exploration|
|Restore configurations|Decision tree|
|Small input, many possibilities|Exhaustive search|

### When not to use it

|**Problem characteristic**|**Consider instead**|
|---|---|
|Repeated equivalent subproblems|Dynamic programming|
|Shortest unweighted path|BFS|
|Search in sorted data|Binary search|
|Contiguous subarray or substring|Sliding window (when applicable)|
|Provably locally optimal choices|Greedy|
|Membership or frequency|Hashing|
|Ordinary reachability|DFS / BFS|

## 03 The fundamental backtracking template

The same recursive structure underlies almost every pattern.

```python
def backtrack(state):
    if is_complete(state):
        record_solution(state)
        return
    for choice in available_choices(state):
        if not is_valid(choice, state):
            continue
        make_choice(choice, state)
        backtrack(state)
        undo_choice(choice, state)
```

```python
def solve(nums):
    result = []
    path = []
    def backtrack(start):
        if is_solution(path):
            result.append(path.copy())
        for i in range(start, len(nums)):
            path.append(nums[i])       # Choose
            backtrack(i + 1)           # Explore
            path.pop()                 # Unchoose
    backtrack(0)
    return result
```

Helper functions are problem-specific placeholders. Return after recording a terminal solution, but continue after recording a nonterminal valid subset.

|**Component**|**Purpose**|
|---|---|
|result|Stores valid solutions|
|path|Current partial solution|
|state|Information for future choices|
|Base case|When recursion stops|
|Choices|What can be selected next|
|Constraints|Which choices are legal|

![Figure 3](images/Backtracking_in_Python/figure-03.png)

**Figure 03.** A simplified trace of two branches, not a complete traversal.

## 04 Backtracking patern classif t cat i i on

|**No.**|**Pattern**|**Classic problem**|
|---|---|---|
|1|Include/exclude|Subsets|
|2|Subsets with duplicates|Subsets II|
|3|Fixed-size combinations|Combinations|
|4|Permutations|Permutations|
|5|Permutations with duplicates|Permutations II|
|6|Unlimited reuse|Combination Sum|
|7|Single-use elements|Combination Sum II|
|8|Multiple choices per position|Letter Combinations|
|9|Constraint-based generation|Generate Parentheses|
|10|String partitioning|Palindrome Partitioning|
|11|Grid backtracking|Word Search|
|12|Constraint satisfaction|N-Queens, Sudoku|
|13|Path enumeration|All Paths From Source to Target|
|14|Optimization|Branch and Bound|

## 05 Patern 1 — Subsets (include / exclude) t

Beginner · Generate every selection or subsequence of distinct elements. Example: nums = [1, 2, 3].

### Approach A: binary include/exclude

```python
def subsets(nums):
    result, path = [], []
    def backtrack(i):
        if i == len(nums):
            result.append(path.copy())
            return
        path.append(nums[i])
        backtrack(i + 1)
        path.pop()
        backtrack(i + 1)  # Exclude
    backtrack(0)
    return result
```

### Approach B: for-loop backtracking

```python
def subsets(nums):
    result, path = [], []
    def backtrack(start):
        result.append(path.copy())
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()
    backtrack(0)
    return result
```

![Figure 4](images/Backtracking_in_Python/figure-04.png)

**Figure 04.** For-loop tree: every node is a valid subset, not just the leaves.

### Dry run

|**Operation**|**Current path**|**Recorded**|
|---|---|---|
|Start|[]|[]|

|**Operation**|**Current path**|**Recorded**|
|---|---|---|
|Choose 1|[1]|[1]|
|Choose 2|[1,2]|[1,2]|
|Choose 3|[1,2,3]|[1,2,3]|
|Undo 3, undo 2|[1]|—|
|Choose 3|[1,3]|[1,3]|
|Undo 3, undo 1|[]|—|
|Choose 2|[2]|[2]|
|Choose 3|[2,3]|[2,3]|
|Undo 3, undo 2|[]|—|
|Choose 3|[3]|[3]|

Complexity: 2ⁿ subsets; time O(n · 2ⁿ) including copying; auxiliary O(n); output O(n · 2ⁿ).

**Key takeaway.** Use i + 1 when each element can be used once and order does not matter. Practice: 78 — Subsets.

## 06 Patern 2 — Subsets with duplicates t

Intermediate · Generate unique subsets when input values repeat. For [1,2,2], output [], [1], [1,2], [1,2,2], [2], [2,2]. Sort to group equal values. Skip repeated sibling choices, but allow duplicates at deeper recursion levels.

![Figure 5](images/Backtracking_in_Python/figure-05.png)

**Figure 05.** The second 2 is skipped at the same level, but choosing it after the first 2 is valid. Red nodes are rejected.

```python
def subsets_with_dup(nums):
    nums = sorted(nums)
    result, path = [], []
    def backtrack(start):
        result.append(path.copy())
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()
    backtrack(0)
    return result
```

Why i > start, not i > 0? Only sibling choices compete for the same position. The latter condition incorrectly prevents [2,2]. Worst-case time and output O(n · 2ⁿ), auxiliary O(n).

**Key takeaway.** Sort + skip same-level duplicates. Practice: 90 — Subsets II.

## 07 Patern 3 — Fixed-size combinat t i ons

Beginner to intermediate · Choose exactly k items, ignoring ordering. For n=4, k=2, output [1,2], [1,3], [1,4], [2,3], [2,4], [3,4].

![Figure 6](images/Backtracking_in_Python/figure-06.png)

**Figure 06.** Increasing indices avoid reordered duplicates; stop at path length k.

```python
def combine(n, k):
    result, path = [], []
    def backtrack(start):
        if len(path) == k:
            result.append(path.copy())
            return
        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1)
            path.pop()
    backtrack(1)
    return result
```

### Prune when too few choices remain

```python
def combine(n, k):
    result, path = [], []
    def backtrack(start):
        if len(path) == k:
            result.append(path.copy())
            return
        needed = k - len(path)
        for i in range(start, n - needed + 2):
            path.append(i)
            backtrack(i + 1)
            path.pop()
    backtrack(1)
    return result
```

Number of combinations: C(n,k) = n! / (k!(n−k)!). Pruned time and output O(k C(n,k)) for 1 ≤ k ≤ n; auxiliary O(k).

**Key takeaway.** Increasing indices and a fixed-length base case. Practice: 77 — Combinations.

## 08 Patern 4 — Permutat t i ons

Intermediate · Generate all possible orderings. Unlike combinations, [1,2] and [2,1] are different.

![Figure 7](images/Backtracking_in_Python/figure-07.png)

**Figure 07.** Six permutations of [1,2,3]. At each level choose any unused element.

### Approach A: visited array

```python
def permute(nums):
    result, path = [], []
    used = [False] * len(nums)
    def backtrack():
        if len(path) == len(nums):
            result.append(path.copy())
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False
    backtrack()
    return result
```

### Approach B: in-place swapping

```python
def permute(nums):
    nums = nums.copy()
    result = []
    def backtrack(start):
        if start == len(nums):
            result.append(nums.copy())
            return
        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]
            backtrack(start + 1)
            nums[start], nums[i] = nums[i], nums[start]
    backtrack(0)
    return result
```

![Figure 8](images/Backtracking_in_Python/figure-08.png)

**Figure 08.** Swapping fixes a prefix; reversing swaps restores the original array.

n! permutations; time and output O(n · n!); auxiliary O(n).

**Key takeaway.** Order matters: loop over all unused elements at each level. Practice: 46 — Permutations.

## 09 Patern 5 — Permutat t i ons with duplicates

Intermediate · For [1,1,2], generate only [1,1,2], [1,2,1], [2,1,1].

### Approach A: sorted array + visited

```python
def permute_unique(nums):
    nums = sorted(nums)
    result, path = [], []
    used = [False] * len(nums)
    def backtrack():
        if len(path) == len(nums):
            result.append(path.copy())
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            if (i > 0 and nums[i] == nums[i - 1]
                    and not used[i - 1]):
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False
    backtrack()
    return result
```

If the previous identical element is still available, select it first. This imposes a canonical index order on equal values.

### Approach B: frequency map

```python
from collections import Counter
def permute_unique(nums):
    result, path = [], []
    counts = Counter(nums)
    def backtrack():
        if len(path) == len(nums):
            result.append(path.copy())
            return
        for num in counts:
            if counts[num] == 0:
                continue
            path.append(num)
            counts[num] -= 1
            backtrack()
            counts[num] += 1
            path.pop()
    backtrack()
    return result
```

![Figure 9](images/Backtracking_in_Python/figure-09.png)

**Figure 09.** Remaining frequencies determine the available choices; restore each count when returning.

Unique permutation count P = n!/(f₁! f₂! … fₘ!). Worst-case time O(n · n!), auxiliary O(n). Frequency map time O(mS + nP), with m distinct values and S partial states.

**Key takeaway.** Use a Counter or duplicate-aware visited tracking. Practice: 47 — Permutations II.

## 10 Patern 6 — Combinat t on Sum (unlimited reuse) i

Intermediate · Select distinct positive candidate values as many times as needed to reach a target. Example: [2,3,6,7], target 7 → [[2,2,3],[7]].

Keep the selected index in the recursive call, so the same value can be reused. Sorting lets you break as soon as a value exceeds the remaining target.

```python
def combination_sum(candidates, target):
    candidates = sorted(candidates)
    result, path = [], []
    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path.copy())
            return
        for i in range(start, len(candidates)):
            num = candidates[i]
            if num > remaining:
                break
            path.append(num)
            backtrack(i, remaining - num)  # Reuse
            path.pop()
    backtrack(0, target)
    return result
```

![Figure 10](images/Backtracking_in_Python/figure-10.png)

**Figure 10.** Remaining target reaches zero at valid solutions. Red states cannot continue under nondecreasing candidate indices.

Let n be candidate count, T target, m minimum positive candidate, d = floor(T/m). Loose bound O(d · nᵈ + n log n) for n≥2, d≥1; auxiliary O(n+d), including sorted copy.

**Key takeaway.** Recurse with i to allow reuse. Practice: 39 — Combination Sum.

## 11 Patern 7 — Combinat t on Sum (single use) i

Intermediate · Each index can be chosen once; duplicate values may be present. Example: [10,1,2,7,6,1,5], target 8 → [[1,1,6],[1,2,5],[1,7],[2,6]].

```python
def combination_sum2(candidates, target):
    candidates = sorted(candidates)
    result, path = [], []
    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path.copy())
            return
        for i in range(start, len(candidates)):
            num = candidates[i]
            if i > start and num == candidates[i - 1]:
                continue
            if num > remaining:
                break
            path.append(num)
            backtrack(i + 1, remaining - num)
            path.pop()
    backtrack(0, target)
    return result
```

Assumes positive candidates.

|**Feature**|**Combination Sum I**|**Combination Sum II**|
|---|---|---|
|Reuse|Unlimited|Once per index|
|Input duplicates|Distinct|Allowed|

|**Feature**|**Combination Sum I**|**Combination Sum II**|
|---|---|---|
|Recursive call|backtrack(i, ...)|backtrack(i+1, ...)|
|Sort|Pruning|Pruning + duplicate handling|
|Skip duplicates|Not needed|Required|
|Maximum depth|Target / minimum|Number of elements|

Worst-case time O(n · 2ⁿ); auxiliary O(n); output proportional to all valid combinations.

**Key takeaway.** Combine same-level duplicate skipping with target-based pruning. Practice: 40 — Combination Sum II.

## 12 Patern 8 — Mult t ple choices per posit i i on

Intermediate · Each position has its own set of possible values. Example: digits = "23".

![Figure 11](images/Backtracking_in_Python/figure-11.png)

**Figure 11.** Phone keypad mapping. Digit 2 has three choices and digit 3 has three choices.

![Figure 12](images/Backtracking_in_Python/figure-12.png)

**Figure 12.** Each recursion level corresponds to one digit; 3 × 3 = 9 results.

```python
def letter_combinations(digits):
    if not digits:
        return []
    mapping = {
        "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
        "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
    }
    result, path = [], []
    def backtrack(index):
        if index == len(digits):
            result.append("".join(path))
            return
        for char in mapping[digits[index]]:
            path.append(char)
            backtrack(index + 1)
            path.pop()
    backtrack(0)
    return result
```

Worst-case time/output O(n · 4ⁿ); auxiliary O(n).

**Key takeaway.** One recursion level per position, with its own choices. Practice: 17 — Letter Combinations of a Phone Number.

## 13 Patern 9 — Constraint-based generat t i on

Intermediate · Generate valid strings or sequences while enforcing rules during recursion.

Generate parentheses: n=3 → ((())), (()()), (())(), ()(()), ()()(). Add an opening parenthesis only when open_count < n; add a closing one only when close_count < open_count.

![Figure 13](images/Backtracking_in_Python/figure-13.png)

**Figure 13.** For n=2, valid prefixes are extended while invalid prefixes are rejected before completion.

```python
def generate_parenthesis(n):
    result, path = [], []
    def backtrack(open_count, close_count):
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if open_count < n:
            path.append("(")
            backtrack(open_count + 1, close_count)
            path.pop()
        if close_count < open_count:
            path.append(")")
            backtrack(open_count, close_count + 1)
            path.pop()
    backtrack(0, 0)
    return result
```

Catalan number Cₙ = C(2n,n)/(n+1). Time and output O(n Cₙ); auxiliary O(n).

**Key takeaway.** Maintain constraints during generation rather than validating every completed string. Practice: 22 — Generate Parentheses.

## 14 Patern 10 — String part t i t i oning

Intermediate · Split a string or array into valid segments. Example: "aab" → [["a","a","b"],["aa","b"]].

![Figure 14](images/Backtracking_in_Python/figure-14.png)

**Figure 14.** Choose a palindromic prefix and recurse on the remainder. Red prefixes are not palindromes.

```python
def partition(s):
    result, path = [], []
    def is_palindrome(left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    def backtrack(start):
        if start == len(s):
            result.append(path.copy())
            return
        for end in range(start, len(s)):
            if not is_palindrome(start, end):
                continue
            path.append(s[start:end + 1])
            backtrack(end + 1)
            path.pop()
    backtrack(0)
    return result
```

|**State**|**Meaning**|
|---|---|
|start|Beginning of unprocessed string|
|end|End of candidate segment|
|s[start:end+1]|Segment under consideration|
|path|Selected valid segments|
|backtrack(end+1)|Explore the rest|

### Optimization: precompute palindrome checks

```python
n = len(s)
pal = [[False] * n for _ in range(n)]
for left in range(n - 1, -1, -1):
    for right in range(left, n):
        pal[left][right] = (
            s[left] == s[right] and
            (right - left <= 1 or pal[left + 1][right - 1])
        )
# Replace the palindrome check with:
# if not pal[start][end]: continue
```

O(n²) preprocessing and memory allow O(1) palindrome lookups. Original time and output O(n · 2ⁿ); auxiliary O(n), excluding output. The DP table cannot eliminate the exponential output count.

**Key takeaway.** Loop over ending positions rather than individual values. Practice: 131 — Palindrome Partitioning; 93 — Restore IP Addresses.

## 15 Patern 11 — Grid backtracking t

Intermediate · Explore a grid without reusing cells within the current path. Word Search allows horizontal and vertical moves only.

![Figure 15](images/Backtracking_in_Python/figure-15.png)

**Figure 15.** Static Word Search visualization: numbered cells spell ABCCED with no repeated cell.

```python
def exist(board, word):
    if not word:
        return True
    if not board or not board[0]:
        return False
    rows, cols = len(board), len(board[0])
    visited = set()
    def backtrack(r, c, index):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or (r, c) in visited
                or board[r][c] != word[index]):
            return False
        if index == len(word) - 1:
            return True
        visited.add((r, c))
        found = (
            backtrack(r + 1, c, index + 1)
            or backtrack(r - 1, c, index + 1)
            or backtrack(r, c + 1, index + 1)
            or backtrack(r, c - 1, index + 1)
        )
        visited.remove((r, c))
        return found
    for r in range(rows):
        for c in range(cols):
            if backtrack(r, c, 0):
                return True
    return False
```

### Alternative: in-place marking

```python
original = board[r][c]
board[r][c] = "#"
# Explore neighbors
board[r][c] = original
```

Use a sentinel that cannot occur in the word. Remove a cell from visited after exploring so another branch may use it. With R × C cells and word length L, time O(RC · 3ᴸ), auxiliary O(min(L,RC)).

**Key takeaway.** Mark, explore neighbors, restore. Practice: 79 — Word Search; 1219 — Path with Maximum Gold.

## 16 Patern 12 — Constraint sat t i sfact i on

Intermediate to advanced · Assign or place values while satisfying several interacting constraints.

### 16.1 N-Queens

Place n queens on an n × n board so no two share a row, column, or diagonal. Place one queen per row.

![Figure 16](images/Backtracking_in_Python/figure-16.png)

**Figure 16.** The 4-Queens problem has exactly two valid configurations.

Diagonal identifiers: descending diagonals have the same r − c; ascending diagonals have the same r + c.

![Figure 17](images/Backtracking_in_Python/figure-17.png)

**Figure 17.** Constant diagonal identifiers support O(1) set membership checks.

```python
def solve_n_queens(n):
    result = []
    board = [["."] * n for _ in range(n)]
    cols, diag1, diag2 = set(), set(), set()
    def backtrack(row):
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if (col in cols or row - col in diag1
                    or row + col in diag2):
                continue
            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            backtrack(row + 1)
            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    backtrack(0)
    return result
```

Conservative time O(n · n! + Sn²), where S is valid solution count. Auxiliary O(n²) including board; output O(Sn²). Store selected columns instead of the board to reduce auxiliary space.

**Key takeaway.** Maintain constraints incrementally. Practice: 51 — N-Queens; 52 — N-Queens II.

### 16.2 Sudoku Solver

For each empty cell, choose a digit that appears in neither its row, column, nor 3 × 3 box.

![Figure 18](images/Backtracking_in_Python/figure-18.png)

**Figure 18.** The highlighted Sudoku cell must satisfy its row, column, and 3 × 3 box constraints.

```python
def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty = []
    def box_id(r, c):
        return (r // 3) * 3 + c // 3
    for r in range(9):
        for c in range(9):
            value = board[r][c]
            if value == ".":
                empty.append((r, c))
            else:
                rows[r].add(value)
                cols[c].add(value)
                boxes[box_id(r, c)].add(value)
    def backtrack(index):
        if index == len(empty):
            return True
        r, c = empty[index]
        b = box_id(r, c)
        for digit in "123456789":
            if (digit in rows[r] or digit in cols[c]
                    or digit in boxes[b]):
                continue
            board[r][c] = digit
            rows[r].add(digit)
            cols[c].add(digit)
            boxes[b].add(digit)
            if backtrack(index + 1):
                return True
            board[r][c] = "."
            rows[r].remove(digit)
            cols[c].remove(digit)
            boxes[b].remove(digit)
        return False
    return backtrack(0)
```

Assumes a valid initial 9 × 9 board; modifies it in place on success. For E empty cells, loose time O(9ᴱ); auxiliary O(E+81). Minimum Remaining Values (MRV) chooses the empty cell with the fewest legal digits to detect contradictions early. Practice: 37 — Sudoku Solver.

## 17 Patern 13 — Path enumerat t on i

Intermediate · Find all valid paths between a source and destination.

DAG example: graph = [[1,2],[3],[3],[]]. Return [[0,1,3],[0,2,3]].

![Figure 19](images/Backtracking_in_Python/figure-19.png)

**Figure 19.** Two paths share the same destination. Both are recorded by backtracking.

```python
def all_paths_source_target(graph):
    result = []
    target = len(graph) - 1
    path = [0]
    def backtrack(node):
        if node == target:
            result.append(path.copy())
            return
        for neighbor in graph[node]:
            path.append(neighbor)
            backtrack(neighbor)
            path.pop()
    backtrack(0)
    return result
```

### Graphs with cycles: path-specific visited set

```python
def all_simple_paths(graph, source, target):
    result = []
    path = [source]
    visited = {source}
    def backtrack(node):
        if node == target:
            result.append(path.copy())
            return
        for neighbor in graph[node]:
            if neighbor in visited:
                continue
            visited.add(neighbor)
            path.append(neighbor)
            backtrack(neighbor)
            path.pop()
            visited.remove(neighbor)
    backtrack(source)
    return result
```

For a DAG with V vertices: worst-case O(V · 2ⱽ) time, O(V) auxiliary. General graphs may have factorially many simple paths.

**Key takeaway.** Permanent visited state is useful for reachability, not for enumerating every simple path. Practice: 797 — All Paths From Source to Target.

## 18 Patern 14 — Opt t i mizaton (branch and bound) i

Advanced · Find the best feasible configuration, maintaining an incumbent and pruning branches that cannot improve it.

Distribute jobs [3,2,3] among k=3 workers to minimize the maximum workload. An optimal assignment has loads [3,2,3].

![Figure 20](images/Backtracking_in_Python/figure-20.png)

**Figure 20.** Balancing jobs minimizes the largest individual workload; here the optimal maximum is 3.

```python
def minimum_time_required(jobs, k):
    jobs = sorted(jobs, reverse=True)
    workers = [0] * k
    best = sum(jobs)
    def backtrack(index, current_max):
        nonlocal best
        if current_max >= best:
            return
        if index == len(jobs):
            best = current_max
            return
        seen_loads = set()
        for w in range(k):
            if workers[w] in seen_loads:
                continue
            seen_loads.add(workers[w])
            workers[w] += jobs[index]
            backtrack(index + 1,
                      max(current_max, workers[w]))
            workers[w] -= jobs[index]
    backtrack(0, 0)
    return best
```

Assumes nonnegative durations and at least one worker.

|**Technique**|**Purpose**|
|---|---|
|Sort jobs descending|Expose poor assignments sooner|
|Maintain best|Incumbent solution|

|**Technique**|**Purpose**|
|---|---|
|current_max >= best|Cannot improve bound|
|Skip identical loads|Eliminate symmetric states|
|nonlocal best|Update across calls|

![Figure 21](images/Backtracking_in_Python/figure-21.png)

**Figure 21.** Branch and bound rejects any partial state whose lower bound cannot beat the best known value.

Time O(kⁿ + n log n) for k≥2; auxiliary O(nk+n+k) since each recursion frame can maintain a set of loads.

**Key takeaway.** Maintain an objective bound, not just validity. Practice: 1723 — Find Minimum Time to Finish All Jobs; 2305 — Fair Distribution of Cookies.

## 19 Pruning — the most important opt i mizat i on

Stop exploration when a branch cannot produce a required solution or improve the objective.

![Figure 22](images/Backtracking_in_Python/figure-22.png)

**Figure 22.** Illustrative pruning: rejecting two partial states reduces visits from 15 to 7. Faded nodes are not explored.

|**Pruning technique**|**Example**|
|---|---|
|Invalid constraint|Queen attacks another queen|
|Exceeded target|Positive sum exceeds target|

|**Pruning technique**|**Example**|
|---|---|
|Insufficient capacity|Too few remaining elements|
|Duplicate choice|Equal sibling choices|
|Symmetry elimination|Equal worker workloads|
|Upper/lower bound|Cost cannot improve incumbent|
|Prefix validation|Invalid parentheses|
|Early termination|One solution is sufficient|

```python
# Remaining capacity
if len(path) + (len(nums) - start) < k:
    return
# Sorted positive candidates
if nums[i] > remaining:
    break
# Duplicate branches
if i > start and nums[i] == nums[i - 1]:
    continue
# Optimization bound
if lower_bound >= best:
    return
```

**Important:** prove that each pruning condition cannot remove a required solution.

## 20 Backtracking vs. recursion vs. DFS vs. DP

Related techniques, but distinct purposes.

|**Feature**|**Recursion**|**DFS**|**Backtracking**|**DP**|
|---|---|---|---|---|
|Purpose|Recursive calls|Explore deeply|Alternative choices|Reuse subproblems|
|Decision tree|Sometimes|Yes|Yes|Sometimes|
|Undo|Not required|Not required|Often|Usually not|
|Pruning|Optional|Optional|Common|Possible|
|Memoization|Optional|Optional|Optional|Common|
|Typical result|Varies|Traversal|Configurations|Count, optimum, feasibility|

![Figure 23](images/Backtracking_in_Python/figure-23.png)

**Figure 23.** Conceptual relationship for recursive implementations. DFS and DP may also be iterative, and backtracking can use memoization.

### DFS vs. backtracking

```python
def dfs(node):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)
def backtrack(node):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            backtrack(neighbor)
    visited.remove(node)
```

Ordinary DFS often permanently marks vertices. Backtracking typically removes path-specific marks when returning.

### Backtracking vs. dynamic programming: subset sum

```python
def can_sum(nums, target):
    def backtrack(i, remaining):
        if remaining == 0:
            return True
        if i == len(nums):
            return False
        return (backtrack(i + 1, remaining - nums[i])
                or backtrack(i + 1, remaining))
    return backtrack(0, target)
```

Time O(2ⁿ). This version supports negative elements.

```python
from functools import lru_cache
def can_sum(nums, target):
    @lru_cache(None)
    def dp(i, remaining):
        if remaining == 0:
            return True
        if i == len(nums) or remaining < 0:
            return False
        return (dp(i + 1, remaining - nums[i])
                or dp(i + 1, remaining))
    return dp(0, target)
```

For nonnegative integer inputs and target T, memoized time and space O(n(T+1)). The negative-remaining prune is not safe for negative candidates.

**Key takeaway.** Generate configurations with backtracking; consider DP for counts, optimization, or feasibility when equivalent states repeat.

## 21 How to calculate backtracking complexity

Estimate the branching factor b, maximum depth d, work per state, and cost of recording output. A rough search tree bound for b≥2 is O(bᵈ), before other work.

### 21.1 Exponential vs. factorial growth

![Figure 24](images/Backtracking_in_Python/figure-24.png)

**Figure 24.** Factorial search spaces grow far faster than exponential subset spaces. Linear vertical scale, n=1 to 8.

|**n**|**Subsets (2ⁿ)**|**Permutations (n!)**|
|---|---|---|
|3|8|6|
|5|32|120|
|8|256|40,320|
|10|1,024|3,628,800|

|**n**|**Subsets (2ⁿ)**|**Permutations (n!)**|
|---|---|---|
|12|4,096|479,001,600|
|15|32,768|1,307,674,368,000|
|20|1,048,576|2,432,902,008,176,640,000|

### 21.2 Search‐space sizes (example)

![Figure 25](images/Backtracking_in_Python/figure-25.png)

**Figure 25.** Search‐space sizes for n = 8 and k = 3, on a logarithmic bar scale. These are output counts, not runtime

For any n and k, compute 2ⁿ, n!, and C(n,k) = n!/[k!(n−k)!].

### 21.3 Complexity cheat sheet

|**Pattern**|**Time bound**|
|---|---|
|Subsets / Subsets II|O(n · 2ⁿ)|
|Pruned combinations|O(k C(n,k))|
|Permutations / Permutations II|O(n · n!) worst case|
|Combination Sum|Exponential in maximum depth|
|Combination Sum II|O(n · 2ⁿ)|
|Letter combinations|O(n · 4ⁿ)|
|Generate parentheses|O(n Cₙ)|
|Palindrome partitioning|O(n · 2ⁿ)|
|Word Search|O(RC · 3ᴸ)|
|N-Queens|O(n · n! + Sn²)|
|Sudoku|O(9ᴱ)|
|DAG path enumeration|O(V · 2ⱽ)|
|Job assignment|O(kⁿ + n log n)|

Cₙ is the Catalan number; S is N-Queens solution count; E is Sudoku empty-cell count; L is searched word length.

### 21.4 Input-size intuition

|**Input size**|**Potentially reasonable approach**|
|---|---|
|n ≤ 8|Full permutations and subsets|
|n ≈ 10|Permutations may need optimization|
|n ≈ 15|Subset exploration|
|n ≈ 20|Carefully optimized exponential search|
|n ≈ 25–40|Strong pruning, meet-in-the-middle, specialized algorithms|
|n ≈ 100|Usually DP, greedy or polynomial time|
|n ≥ 100,000|Usually near-linear or O(n log n)|

Heuristics only: output size, time limit, memory, language, and pruning all matter.

## 22 Common backtracking mistakes

Recognize these failure modes before debugging a recursive search.

### 1. Forgetting to undo a choice

```python
# Incorrect: no restoration
path.append(nums[i])
backtrack(i + 1)
# Correct
path.append(nums[i])
backtrack(i + 1)
path.pop()
```

Without pop(), elements from previous branches contaminate later branches. (The snippets above are separate alternatives.)

### 2. Not copying the path

```python
# Incorrect
result.append(path)
# Correct
result.append(path.copy())
```

Python lists are mutable. Appending path stores a reference to the same list, which is subsequently modified.

![Figure 26](images/Backtracking_in_Python/figure-26.png)

**Figure 26.** Copying the current path preserves each recorded answer after the recursion mutates and empties the original list.

### 3. Using the wrong recursive index

|**Recursive call**|**Meaning**|
|---|---|
|backtrack(i + 1)|Move past selected index|
|backtrack(i)|Allow reuse|
|backtrack(index + 1)|Advance decision position|
|backtrack(end + 1)|Move past segment|
|backtrack()|Recompute choices from current state|

Confusing i and i+1 may miss solutions, cause unintended reuse, or cause infinite recursion.

### 4. Incorrect duplicate skipping

```python
# Incorrect for Subsets II
if i > 0 and nums[i] == nums[i - 1]:
    continue
# Correct
if i > start and nums[i] == nums[i - 1]:
    continue
```

### 5. Incorrect base case

```python
# Subsets: record every node
result.append(path.copy())
# Permutations: record only complete paths
if len(path) == len(nums):
    result.append(path.copy())
    return
# Combinations: record only length k
if len(path) == k:
    result.append(path.copy())
    return
```

### 6. Returning too early

```python
for choice in choices:
    if backtrack(choice):
        return True
```

Appropriate for existence, but not for enumeration of all answers.

### 7. Forgetting to restore all state

```python
path.pop()
used[i] = False
remaining += nums[i]
```

Restore every mutable change unless intentionally keeping a successful solution. Immutable arguments such as remaining - nums[i] need no manual restoration. Only add back to remaining if it was decremented in the current frame.

### 8. Mutable default argument

```python
# Avoid
def backtrack(path=[]):
    ...
# Prefer
def solve():
    path = []
    def backtrack():
        ...
```

Default arguments are evaluated once and may unintentionally share state across calls.

## 23 Master patern recognit t i on decision tree

Use this heuristic to identify the likely backtracking family. Problems can combine patterns; optimization bounds can be added to any suitable search.

![Figure 27](images/Backtracking_in_Python/figure-27.png)

**Figure 27.** Decision tree for selecting a backtracking family. Ask additional questions about reuse, duplicates, and required output afterward.

|**Question**|**Modification**|
|---|---|
|Duplicates?|Sort and skip, or frequency map|
|Reuse allowed?|Recurse from i instead of i+1|
|One answer?|Boolean, stop on success|
|All answers?|Record each and continue|
|Count only?|Accumulate counts|
|Best answer?|Maintain incumbent and prune|
|Repeated states?|Consider memoization|
|Constrained choices?|Validate before recursion|

## 24 The four essental backtracking templates i

Master these conceptual templates instead of memorizing every problem. Implement helper functions for the particular problem.

### Template A — Subsets and combinations

```python
def backtrack(start):
    if is_solution(path):
        result.append(path.copy())
    for i in range(start, len(nums)):
        if not is_valid(i):
            continue
        path.append(nums[i])
        backtrack(i + 1)
        path.pop()
```

Use for subsets, Subsets II, fixed-size combinations (add a terminal return), and Combination Sum II.

### Template B — Permutations and assignments

```python
def backtrack():
    if len(path) == n:
        result.append(path.copy())
        return
    for i in range(n):
        if used[i]:
            continue
        used[i] = True
        path.append(nums[i])
        backtrack()
        path.pop()
        used[i] = False
```

Use for permutations, unique permutations (add duplicate handling), ordered arrangements.

### Template C — Position-based choices and constraints

```python
def backtrack(index):
    if index == total_positions:
        record_solution()
        return
    for choice in available_choices(index):
        if not is_valid(choice):
            continue
        make_choice(choice)
        backtrack(index + 1)
        undo_choice(choice)
```

Use for letter combinations, N-Queens, Sudoku, parentheses (may use counters instead of one index).

### Template D — Grid and graph paths

```python
def backtrack(node):
    if not is_valid(node):
        return
    visited.add(node)
    path.append(node)
    if is_target(node):
        result.append(path.copy())
    else:
        for neighbor in neighbors(node):
            backtrack(neighbor)
    path.pop()
    visited.remove(node)
```

Use for word search, simple paths, mazes, and grid optimization with problem-specific stopping and validity checks.

## 25 How to solve a new problem in an interview

Use this systematic process to derive the solution.

#### 01 Identify the search space

Choose elements, order them, assign values, or explore paths.

#### 02 Define recursive state

start, index, remaining, visited, constraints.

#### 03 Determine available choices

Any element, later indices, neighbors, or possible digits.

#### 04 Define the base case

When is the solution complete or branch invalid?

#### 05 Choose, explore, unchoose

Keep mutable changes symmetrical.

#### 06 Add pruning

Reject impossible targets, duplicates, invalid choices, bad bounds.

#### 07 Analyze complexity

States, depth, work per state, output size.

#### 08 Test edge cases

Empty input, single element, duplicates, impossible or unique solutions.

### Example: Combination Sum II

|**Question**|**Answer**|
|---|---|
|What is needed?|All unique combinations|
|Does order matter?|No|

|**Question**|**Answer**|
|---|---|
|Can I reuse an index?|No|
|Duplicates?|Yes|
|State|start, remaining, path|
|Base case|remaining == 0|
|Explore|backtrack(i + 1, remaining - num)|
|Prune|Duplicate choices and oversized positive candidates|
|Undo|path.pop()|

## 26 Backtracking pract i ce problems

Printable practice tracker: 24 problems arranged by pattern and learning difficulty, not by a specific company.

**Level 1 — Foundations**

|**Done**|**No.**|**Problem**|**Pattern**|
|---|---|---|---|
|□|78|Subsets|Include/exclude|
|□|77|Combinations|Fixed size|
|□|46|Permutations|Ordering|
|□|17|Letter Combinations of a Phone Number|Position-based choices|
|□|784|Letter Case Permutation|Multiple choices|

**Level 2 — Duplicates and pruning**

|**Done**|**No.**|**Problem**|**Pattern**|
|---|---|---|---|
|□|90|Subsets II|Duplicates|
|□|47|Permutations II|Unique orderings|
|□|39|Combination Sum|Unlimited reuse|
|□|40|Combination Sum II|Single use|
|□|216|Combination Sum III|Fixed size + target|
|□|22|Generate Parentheses|Constraints|

### Level 3 — Partitioning and paths

|**Done**|**No.**|**Problem**|**Pattern**|
|---|---|---|---|
|□|131|Palindrome Partitioning|String partitioning|

|**Done**|**No.**|**Problem**|**Pattern**|
|---|---|---|---|
|□|93|Restore IP Addresses|Segment validation|
|□|79|Word Search|Grid traversal|
|□|797|All Paths From Source to Target|Graph paths|
|□|1219|Path with Maximum Gold|Grid optimization|
|□|980|Unique Paths III|Visit constraints|

**Level 4 — Advanced constraint solving**

|**Done**|**No.**|**Problem**|**Pattern**|
|---|---|---|---|
|□|51|N-Queens|Placement|
|□|52|N-Queens II|Counting|
|□|37|Sudoku Solver|Constraint satisfaction|
|□|473|Matchsticks to Square|Symmetry pruning|
|□|698|Partition to K Equal Sum Subsets|Assignments|
|□|2305|Fair Distribution of Cookies|Optimization|
|□|1723|Find Minimum Time to Finish All Jobs|Branch and bound|

Progress: ______ / 24 completed. Mark a problem after solving it independently and reviewing its complexity.

## 27 Seven-day study plan

For each problem: draw a small recursion tree, identify state and constraints, write code without looking, dry-run it, analyze complexity, and revisit later.

|**Day**|**Topics**|**Practice**|
|---|---|---|
|1|Recursion trees, include/exclude, choose/unchoose|Subsets, Combinations|
|2|Ordering and visited state|Permutations, Permutations II|
|3|Duplicates and target sums|Subsets II, Combination Sum I & II|
|4|Position-based decisions and constraints|Letter Combinations, Generate Parentheses|
|5|String partitioning|Palindrome Partitioning, Restore IP Addresses|
|6|Grid and graph backtracking|Word Search, All Paths, Path with Maximum Gold|
|7|Advanced constraints and pruning|N‐Queens, Sudoku, Finish All Jobs (1723)|

## 28 Test your understanding

Choose one answer for each question before consulting the answer key.

##### 1. Which recursive call allows the same candidate to be reused?

- A. backtrack(i + 1) □ B. backtrack(i)

- C. backtrack(i - 1)

##### 2. Why use path.copy() when recording a solution?

□ A. To sort the path □ B. To reduce depth □ C. To preserve the solution before the path changes

##### 3. Correct duplicate-skipping condition for Subsets II?

- A. i > start and nums[i] == nums[i - 1] □ B. i > 0 and nums[i] == nums[i - 1]

□ C. nums[i] in path

##### 4. How should all simple paths in a cyclic graph be enumerated?

- A. Permanent visited set

□ B. Path-specific visited set that is restored □ C. Never track visited vertices

##### 5. How many permutations of five distinct elements?

□ A. 25 □ B. 32 □ C. 120

##### 6. When can a minimization branch be pruned?

- A. Its lower bound is at least the best known cost

□ B. Whenever recursion becomes deep □ C. Whenever the path differs from the best path

##### 7. When record a solution in the for-loop subsets template?

- A. Only at maximum depth

□ B. At every recursion node □ C. Only after removing the last element

##### 8. When is dynamic programming especially useful instead of plain backtracking?

- A. Whenever recursion is used

- B. Only when all solutions must be listed

- C. Equivalent subproblems repeat and only their results are needed

### Answer key

|**No.**|**Answer**|**Explanation**|
|---|---|---|
|1|B|Keeping the same index allows reuse, as in Combination Sum I.|
|2|C|Copying prevents later append/pop operations from changing stored solutions.|
|3|A|Skip duplicate siblings, not repeated values selected deeper.|
|4|B|Restore visited marks to permit other paths while avoiding cycles in the current path.|
|5|C|5! = 120.|
|6|A|A valid lower bound at least as large as the incumbent proves no improvement.|
|7|B|Every partial selection is itself a valid subset, including empty.|
|8|C|Memoization avoids re-solving subproblems for counting, feasibility and optimization.|

Score: ______ / 8

## 29 Final revision cheat sheet

Use these mappings and snippets for quick review.

### 29.1 Pattern-to-template mapping

|**Problem type**|**Essential technique**|
|---|---|
|Subsets|Record every node|
|Include/exclude|Two recursive branches|
|Combinations|Increasing index + fixed length|
|Permutations|Visited array or swapping|
|Duplicate subsets|Sort + same-level duplicate skipping|
|Duplicate permutations|Frequency map or visited-aware skip|
|Unlimited reuse|Recurse with i|
|Single use|Recurse with i+1|
|Target sum|Maintain remaining target|
|String generation|One decision per position|

|**Problem type**|**Essential technique**|
|---|---|
|String partitioning|Choose ending index|
|Grid search|Mark, explore, restore|
|N-Queens|Column and diagonal sets|
|Sudoku|Row, column and box constraints|
|Graph paths|Path-specific visited state|
|Optimization|Maintain best + bound|

### 29.2 Essential Python statements

```python
# Choose / explore / unchoose
path.append(value)
backtrack(next_state)
path.pop()
# Record a list-based or string-based solution
result.append(path.copy())
result.append("".join(path))
# Use each index once / allow reuse
backtrack(i + 1)
backtrack(i)
# Skip same-level duplicates
if i > start and nums[i] == nums[i - 1]:
    continue
# Track used elements
used[i] = True
backtrack()
used[i] = False
# Track path-specific visited states
visited.add(node)
backtrack(node)
visited.remove(node)
# Stop an unpromising optimization branch
if lower_bound >= best:
    return
```

### 29.3 The backtracking mental model

![Figure 28](images/Backtracking_in_Python/figure-28.png)

**Figure 28.** Reusable backtracking mental model: define state, choose, explore, undo, and try the next choice.

## 30 Final takeaways

Most backtracking problems are variations of four fundamental ideas.

![Figure 29](images/Backtracking_in_Python/figure-29.png)

**Figure 29.** Four recurring ideas: selection, arrangement, constraints, and exploration.

### Six questions to ask yourself

|**01**|What is my current state?|**02**|What choices are available?|
|---|---|---|---|
|**03**|Which choices are valid?|**04**|When is my solution complete?|
|**05**|How do I undo my choice?|**06**|Which branches can I safely prune?|

**The golden rule** Choose a possibility, explore it completely, undo the choice, and try the next possibility. Never explore a branch that you can prove is unnecessary.
