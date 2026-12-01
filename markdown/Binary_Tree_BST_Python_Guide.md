# BINARY TREE / BST

### Complete pattern-based guide in Python

A practical reference for hierarchical data structures, recursion, searching, traversal, ordering and optimization. Learn reusable patterns, recognize when to apply them, and solve unfamiliar tree problems independently.

### 1. Learning roadmap

![Figure 1](images/Binary_Tree_BST_Python_Guide/figure-01.png)

**Figure 1.** Learning sequence from fundamentals to advanced practice.

|**Stage**|**Topics**|
|---|---|
|Fundamentals|Tree structure, terminology, properties|
|Traversals|Preorder, inorder, postorder, BFS|
|Core patterns|Top-down, bottom-up, path tracking|
|Intermediate|Diameter, LCA, subtree comparison|
|BST patterns|Search, insertion, deletion, validation|
|Advanced|Construction, serialization, prefix sum|
|Mastery|Recognition, templates, practice|

## Part I — Fundamentals

### 2. What is a binary tree?

A binary tree is a hierarchical data structure in which each node has at most two children: left and right. Unlike arrays and linked lists, trees represent nonlinear relationships.

![Figure 2](images/Binary_Tree_BST_Python_Guide/figure-02.png)

**Figure 2.** Six nodes and three levels. Root = 1; leaf nodes = 4, 5, 6; internal nodes = 1, 2, 3.

#### 2.1 Important terminology

|**Term**|**Meaning**|**Example**|
|---|---|---|
|Root|Topmost node|1|
|Parent|Node with children|2|
|Child|Node below a parent|4|
|Leaf|Node without children|4, 5, 6|
|Sibling|Same parent|4 and 5|
|Subtree|Node and descendants|2, 4, 5|
|Depth|Edges from root|Depth of 5 = 2|
|Height|Longest downward path|Root = 2 edges|
|Level|Nodes at same depth|2 and 3|
|Ancestor|Node above another|1 above 5|
|Descendant|Node below another|5 below 1|

Convention: height in Python templates is measured in nodes (empty = 0, leaf = 1); diameter is measured in edges.

### 3. Types of binary trees

![Figure 3](images/Binary_Tree_BST_Python_Guide/figure-03.png)

**Figure 3.** Full: zero or two children; complete: last level filled from left; perfect: all internal nodes have two children and all leaves share a depth; balanced: child heights differ by at most one at every node; skewed: only one child per internal node.

#### Important mathematical properties

|**Property**|**Formula**|
|---|---|
|Maximum nodes at depth d|2^d|
|Maximum nodes in h levels|2^h − 1|
|Number of edges|n − 1|
|Minimum possible height|ceil(log2(n + 1))|
|Maximum possible height|n|
|Leaves in perfect tree|2^(h − 1)|
|Null child pointers|n + 1|

### 4. Binary tree vs. Binary Search Tree (BST)

For every node in a strict BST, all values in its left subtree are smaller and all values in its right subtree are larger. Both subtrees must also be BSTs.

![Figure 4](images/Binary_Tree_BST_Python_Guide/figure-04.png)

**Figure 4.** Ordinary trees have no ordering requirement; BSTs obey left < node < right.

|**Feature**|**Binary tree**|**BST**|
|---|---|---|
|Maximum children|2|2|
|Ordered values|Not required|Yes|
|Searching|O(n)|O(h)|
|Inorder|Arbitrary|Sorted|
|Minimum / maximum|O(n)|O(h)|
|Typical use|Hierarchy|Ordered data|

![Figure 5](images/Binary_Tree_BST_Python_Guide/figure-05.png)

**Figure 5.** The same seven values can produce radically different tree shapes.

### 5. Binary tree implementation in Python

#### Node definition and construction

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)
```

![Figure 6](images/Binary_Tree_BST_Python_Guide/figure-06.png)

**Figure 6.** Tree created by assigning child references.

#### Build trees from level-order test cases

Coding platforms often use level-order arrays with None for a missing child. `from collections import deque def build_tree(values): if not values or values[0] is None: return None root = TreeNode(values[0]) queue = deque([root]) i = 1 while queue and i < len(values): node = queue.popleft() if values[i] is not None: node.left = TreeNode(values[i]) queue.append(node.left) i += 1 if i < len(values): if values[i] is not None: node.right = TreeNode(values[i]) queue.append(node.right) i += 1 return root`

```python
root = build_tree([1, 2, 3, 4, 5, None, 6])
```

## Part II — Tree traversals

**6. The four fundamental traversals**

![Figure 7](images/Binary_Tree_BST_Python_Guide/figure-07.png)

**Figure 7.** Traversal families: three depth-first orders and breadth-first level order.

![Figure 8](images/Binary_Tree_BST_Python_Guide/figure-08.png)

**Figure 8.** The four traversal orders: read each sequence from left to right to follow every visitation step.

### 7. Depth-first search (DFS)

DFS explores a branch deeply before another. It is generally implemented with recursion or a stack.

#### 7.1 Preorder

**Root → Left → Right**

```python
def preorder(root):
    result = []
    def dfs(node):
        if not node:
            return
        result.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return result
```

Output: [1, 2, 4, 5, 3, 6, 7]. Applications: Copying, serialization, hierarchy and top-down propagation.

#### 7.2 Inorder

##### Left → Root → Right

```python
def inorder(root):
    result = []
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        result.append(node.val)
        dfs(node.right)
    dfs(root)
    return result
```

Output: [4, 2, 5, 1, 6, 3, 7]. Applications: Sorted BST traversal, kth smallest, validation, adjacent values.

#### 7.3 Postorder

##### Left → Right → Root

```python
def postorder(root):
    result = []
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        dfs(node.right)
        result.append(node.val)
    dfs(root)
    return result
```

Output: [4, 5, 2, 6, 7, 3, 1]. Applications: Height, diameter, sums, balance and maximum path sum.

#### Universal DFS template

```python
def dfs(node):
    if not node:
        return
    # Preorder processing
    dfs(node.left)
    # Inorder processing
    dfs(node.right)
    # Postorder processing
```

|**Traversal**|**When processed**|**Mental model**|
|---|---|---|
|Preorder|Before children|Parent first|

|**Traversal**|**When processed**|**Mental model**|
|---|---|---|
|Inorder|Between children|Sorted BST order|
|Postorder|After children|Children first|

#### 7.4 Iterative DFS

Replace the recursive call stack with an explicit stack. In preorder, push the right child first so the left child is processed first.

```python
def preorder_iterative(root):
    if not root:
        return []
    stack = [root]
    result = []
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result
def inorder_iterative(root):
    stack = []
    result = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result
def postorder_iterative(root):
    if not root:
        return []
    stack = [root]
    result = []
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return result[::-1]
```

The last method generates Root → Right → Left, then reverses it. All traversals take O(n) time, O(h) auxiliary stack space, and O(n) output space.

### 8. Breadth-first search (BFS)

BFS explores the tree level by level using a queue.

![Figure 9](images/Binary_Tree_BST_Python_Guide/figure-09.png)

**Figure 9.** BFS finishes levels 0, 1 and 2 in order: 1 → 2 → 3 → 4 → 5 → 6 → 7.

#### Universal BFS template

```python
from collections import deque
def level_order(root):
    if not root:
        return []
    queue = deque([root])
    result = []
    while queue:
        level = []
        level_size = len(queue)
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
```

Output: [[1], [2, 3], [4, 5, 6, 7]]. Capturing level_size before processing separates current and next levels.

|**Feature**|**DFS**|**BFS**|
|---|---|---|
|Structure|Stack / recursion|Queue|
|Exploration|Depth first|Level first|
|Time|O(n)|O(n)|
|Auxiliary space|O(h)|O(w)|
|Subtree calculations|Excellent|Less natural|
|Level problems|Possible|Excellent|
|Nearest leaf|Possible|Excellent|
|Root-to-leaf paths|Excellent|Possible|

|**Feature**|**DFS**|**BFS**|
|---|---|---|
|Sorted BST traversal|Inorder|Not suitable|

## Part III — Core binary tree patterns

### 9. Master pattern recognition table

|**Pattern**|**Recognition signals**|**Technique**|
|---|---|---|
|Subtree aggregation|Height, count, sum, balance|Bottom-up DFS|
|Top-down propagation|Depth, inherited constraints|Top-down DFS|
|Path tracking|Root-to-leaf, target sum|DFS + backtracking|
|Global optimization|Diameter, maximum path sum|DFS + global result|
|Structural comparison|Same tree, mirror, symmetry|Parallel DFS|
|Common ancestor|Relationship between nodes|Recursive DFS|
|Tree transformation|Invert, flatten, prune|Pointer manipulation|
|Level processing|Averages, right view|BFS|
|Ordered search|Search, min, max|BST property|
|Range validation|Valid BST, bounds|DFS + bounds|
|Ordered traversal|Kth smallest, successor|Inorder|
|Construction|Rebuild from traversals|Divide and conquer|
|Serialization|Encode / decode|DFS / BFS|
|Downward paths|Count target sums|DFS + prefix sum|
|Tree as graph|Distance K, spreading|Parent mapping + BFS|

### Pattern 01 — Bottom-up DFS (subtree aggregation)

Easy → Medium · Foundation. Solve the left and right subtrees, then combine their answers at the parent.

![Figure 10](images/Binary_Tree_BST_Python_Guide/figure-10.png)

**Figure 10.** Bottom-up information flows from children toward their parent.

```python
def dfs(node):
    if not node:
        return BASE_VALUE
    left = dfs(node.left)
    right = dfs(node.right)
    return combine(node.val, left, right)
```

BASE_VALUE and combine are placeholders. Use this pattern when a property depends on subtree properties.

#### Example 1: Maximum depth (LC 104)

```python
def max_depth(root):
    if not root:
        return 0
    left = max_depth(root.left)
    right = max_depth(root.right)
    return 1 + max(left, right)
```

![Figure 11](images/Binary_Tree_BST_Python_Guide/figure-11.png)

**Figure 11.** Each node returns its height to the parent; root height = 3.

|**Node**|**Left height**|**Right height**|**Returned height**|
|---|---|---|---|
|4|0|0|1|
|5|0|0|1|

|**Node**|**Left height**|**Right height**|**Returned height**|
|---|---|---|---|
|2|1|1|2|
|3|0|0|1|
|1|2|1|3|

#### Examples 2–3: Count and sum nodes

```python
def count_nodes(root):
    if not root:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)
def tree_sum(root):
    if not root:
        return 0
    return root.val + tree_sum(root.left) + tree_sum(root.right)
```

#### Example 4: Balanced binary tree (LC 110)

Naively recalculating heights may take O(n²). Compute balance and height in one traversal; −1 is a sentinel for an unbalanced subtree.

```python
def is_balanced(root):
    def dfs(node):
        if not node:
            return 0
        left = dfs(node.left)
        if left == -1:
            return -1
        right = dfs(node.right)
        if right == -1:
            return -1
        if abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    return dfs(root) != -1
```

All four optimized examples: O(n) time, O(h) auxiliary space. Think postorder whenever the parent needs its children’s answers.

### Pattern 02 — Top-down DFS (information propagation)

Easy → Medium · Foundation. Pass information from ancestors to descendants through arguments.

![Figure 12](images/Binary_Tree_BST_Python_Guide/figure-12.png)

**Figure 12.** Inherited information flows from the root toward the leaves.

```python
def dfs(node, state):
    if not node:
        return
    new_state = update(state, node.val)
    dfs(node.left, new_state)
    dfs(node.right, new_state)
```

#### Example 1: Maximum depth, top-down

```python
def max_depth_top_down(root):
    answer = 0
    def dfs(node, depth):
        nonlocal answer
        if not node:
            return
        answer = max(answer, depth)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)
    dfs(root, 1)
    return answer
```

#### Example 2: Count good nodes (LC 1448)

A node is good if no earlier node on its root-to-node path has a greater value.

```python
def good_nodes(root):
    def dfs(node, max_so_far):
        if not node:
            return 0
        good = int(node.val >= max_so_far)
        max_so_far = max(max_so_far, node.val)
        return (good + dfs(node.left, max_so_far)
                     + dfs(node.right, max_so_far))
    return dfs(root, float("-inf"))
```

![Figure 13](images/Binary_Tree_BST_Python_Guide/figure-13.png)

**Figure 13.** Four good nodes (green); the current maximum travels downward and counts travel upward.

|**Question**|**Top-down**|**Bottom-up**|
|---|---|---|
|Information|Ancestors|Descendants|
|Passed via|Arguments|Return values|
|Typical order|Preorder|Postorder|
|Example|Current path sum|Subtree height|
|Mental model|What do I know from above?|What do my children tell me?|

Time O(n), auxiliary space O(h).

### Pattern 03 — Root-to-leaf paths and backtracking

Easy → Medium. Recognize root-to-leaf paths, target sums, all paths or accumulated branch values.

#### Example 1: Path Sum (LC 112)

Determine whether a root-to-leaf path adds up to a target.

![Figure 14](images/Binary_Tree_BST_Python_Guide/figure-14.png)

**Figure 14.** Highlighted path 5 → 4 → 11 → 2 sums to 22.

```python
def has_path_sum(root, target):
    if not root:
        return False
    target -= root.val
    if not root.left and not root.right:
        return target == 0
    return (has_path_sum(root.left, target)
            or has_path_sum(root.right, target))
```

|**Current node**|**Remaining target**|
|---|---|
|Initial|22|
|5|17|
|4|13|
|11|2|
|2|0|

Time O(n), space O(h).

#### Example 2: Path Sum II (LC 113)

Store every matching path rather than returning a boolean.

```python
def path_sum(root, target):
    result = []
    path = []
    def dfs(node, remaining):
        if not node:
            return
        path.append(node.val)
        remaining -= node.val
        if not node.left and not node.right:
            if remaining == 0:
                result.append(path.copy())
        else:
            dfs(node.left, remaining)
            dfs(node.right, remaining)
        path.pop()
    dfs(root, target)
    return result
```

![Figure 15](images/Binary_Tree_BST_Python_Guide/figure-15.png)

**Figure 15.** All 11 states of the backtracking example. Green nodes form the current path; each recorded leaf is

```python
path.append(node.val)  # Choose
dfs(node.left)
dfs(node.right)        # Explore
path.pop()             # Undo
```

Use path.copy() when saving a path; otherwise entries reference the same mutable list. Time O(n + L), where L is total values in returned paths. Auxiliary space O(h), excluding output.

### Pattern 04 — Global optimization using DFS

Medium → Hard · Important. Separate the answer returned to the parent from the candidate used to update the overall answer.

#### Example 1: Diameter of binary tree (LC 543)

The longest path between any two nodes, in edges, need not pass through the root. Candidate = L + R; returned height = 1 + max(L, R).

![Figure 16](images/Binary_Tree_BST_Python_Guide/figure-16.png)

**Figure 16.** Diameter = 3 edges: 4 → 2 → 1 → 3.

```python
def diameter_of_binary_tree(root):
    diameter = 0
    def dfs(node):
        nonlocal diameter
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        diameter = max(diameter, left + right)
        return 1 + max(left, right)
    dfs(root)
    return diameter
```

|**Node**|**L height**|**R height**|**Candidate**|**Return**|
|---|---|---|---|---|
|4|0|0|0|1|
|5|0|0|0|1|
|2|1|1|2|2|
|3|0|0|0|1|
|1|2|1|3|3|

#### Example 2: Maximum path sum (LC 124)

Find the maximum sum of any nonempty simple path.

![Figure 17](images/Binary_Tree_BST_Python_Guide/figure-17.png)

**Figure 17.** Maximum = 42 (15 + 20 + 7). The optimal path excludes the negative root.

```python
def max_path_sum(root):
    best = float("-inf")
    def dfs(node):
        nonlocal best
        if not node:
            return 0
        left = max(0, dfs(node.left))
        right = max(0, dfs(node.right))
        best = max(best, node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return best
```

The tree is assumed nonempty. Discard negative child gains; initialize best to negative infinity for an all-negative tree.

```python
def dfs(node):
    if not node:
        return BASE
    left = dfs(node.left)
    right = dfs(node.right)
    update_global_answer(node, left, right)
    return extendable_answer(node, left, right)
```

|**Problem**|**Global candidate**|**Return to parent**|
|---|---|---|
|Diameter|L + R heights|1 + max height|
|Maximum path sum|Value + L + R gain|Value + max gain|
|Longest univalue path|Matching L + R lengths|Longer matching branch|

O(n) time, O(h) space. A global path can use two branches, but only one can extend to a parent.

### Pattern 05 — Parallel DFS (tree comparison)

Easy → Medium. Traverse two trees or subtrees simultaneously.

#### Example 1: Same tree (LC 100)

```python
def is_same_tree(p, q):
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    return (is_same_tree(p.left, q.left)
            and is_same_tree(p.right, q.right))
```

#### Example 2: Symmetric tree (LC 101)

![Figure 18](images/Binary_Tree_BST_Python_Guide/figure-18.png)

**Figure 18.** Compare opposite branches across the mirror axis; matching colors identify corresponding nodes.

```python
def is_symmetric(root):
    def mirror(a, b):
        if not a and not b:
            return True
        if not a or not b:
            return False
        return (a.val == b.val
                and mirror(a.left, b.right)
                and mirror(a.right, b.left))
    return not root or mirror(root.left, root.right)
```

#### Example 3: Subtree of another tree (LC 572)

```python
def is_subtree(root, sub_root):
    if not sub_root:
        return True
    if not root:
        return False
    if is_same_tree(root, sub_root):
        return True
    return (is_subtree(root.left, sub_root)
            or is_subtree(root.right, sub_root))
```

|**Problem**|**Time**|**Auxiliary space**|
|---|---|---|
|Same tree|O(n) for equally sized trees|O(h)|
|Symmetric|O(n)|O(h)|
|Subtree|O(n × m) worst case|O(h)|

For subtree, n = main tree size, m = candidate subtree size, h = main tree height. Serialization or subtree IDs can improve runtime.

### Pattern 06 — Lowest Common Ancestor (LCA)

Medium · Important. The deepest common ancestor of two nodes, allowing a node to be its own descendant.

![Figure 19](images/Binary_Tree_BST_Python_Guide/figure-19.png)

**Figure 19.** For p = 6 and q = 7, LCA = 5.

#### Example: General binary tree (LC 236)

If left and right subtrees each find a target, the current node is the LCA.

```python
def lowest_common_ancestor(root, p, q):
    if not root or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right
```

|**Left result**|**Right result**|**Return**|
|---|---|---|
|None|None|None|
|Found|None|Left|
|None|Found|Right|
|Found|Found|Current node|

O(n) time, O(h) space. Assumes both target nodes exist; otherwise verify existence or track found nodes.

### Pattern 07 — Tree transformation

Easy → Medium. Modify pointers or return the new root of a transformed subtree.

#### Example 1: Invert binary tree (LC 226)

![Figure 20](images/Binary_Tree_BST_Python_Guide/figure-20.png)

**Figure 20.** Inversion swaps left and right children at every node.

#### Example 2: Binary tree pruning (LC 814)

Given only 0s and 1s, remove every subtree that contains no 1.

```python
def prune_tree(root):
    if not root:
        return None
    root.left = prune_tree(root.left)
    root.right = prune_tree(root.right)
    if root.val == 0 and not root.left and not root.right:
        return None
    return root
```

#### Example 3: Flatten to linked list (LC 114)

Convert to a right-only linked list in preorder. Use reverse preorder: Right → Left → Root.

![Figure 21](images/Binary_Tree_BST_Python_Guide/figure-21.png)

**Figure 21.** Preorder becomes the right-only chain 1 → 2 → 3 → 4 → 5 → 6.

`def flatten(root): prev = None def dfs(node): nonlocal prev if not node: return dfs(node.right) dfs(node.left) node.right = prev node.left = None prev = node dfs(root)` All three: O(n) time, O(h) stack. Capture returned subtree roots when modifying pointers.

### Pattern 08 — Level-by-level processing

Easy → Medium. Consider BFS for levels, rows, nearest nodes, or side views.

#### Example 1: Right side view (LC 199)

![Figure 22](images/Binary_Tree_BST_Python_Guide/figure-22.png)

**Figure 22.** Last node at each BFS level yields [1, 3, 4].

```python
def right_side_view(root):
    if not root:
        return []
    queue = deque([root])
    result = []
    while queue:
        size = len(queue)
        for i in range(size):
            node = queue.popleft()
            if i == size - 1:
                result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result
```

**Example 2: Zigzag level order (LC 103)** `def zigzag_level_order(root): if not root: return [] queue = deque([root]) result = [] reverse = False while queue: level = [] for _ in range(len(queue)): node = queue.popleft() level.append(node.val) if node.left: queue.append(node.left) if node.right: queue.append(node.right) if reverse: level.reverse() result.append(level) reverse = not reverse return result`

![Figure 23](images/Binary_Tree_BST_Python_Guide/figure-23.png)

**Figure 23.** Zigzag alternates level direction: [[1], [3, 2], [4, 5, 6, 7]].

#### Example 3: Minimum depth (LC 111)

The first leaf encountered by BFS has minimum depth.

```python
def min_depth(root):
    if not root:
        return 0
    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if not node.left and not node.right:
            return depth
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))
    return 0
```

|**BFS problem**|**Modification**|
|---|---|
|Level order|Store each level|
|Right / left side view|Keep last / first node|
|Average|Sum / level size|
|Zigzag|Reverse alternate levels|
|Minimum depth|Return first leaf|
|Largest value in row|Track maximum|
|Maximum level sum|Track sum and best level|

O(n) time, O(w) auxiliary space, excluding output.

## Part IV — Binary search tree patterns

Exploit ordering instead of treating the BST as an ordinary tree. The most important techniques are ordered search, inorder traversal and range constraints.

### Pattern 09 — BST search and ordered operations

Easy → Medium. At each comparison, eliminate an entire subtree.

#### Example 1: Search in BST (LC 700)

![Figure 24](images/Binary_Tree_BST_Python_Guide/figure-24.png)

**Figure 24.** BST search example: target 6 is found by comparing 8 → 3 → 6.

|**Target**|**Node comparisons**|**Result**|
|---|---|---|
|1|8 → 3 → 1|Found|
|3|8 → 3|Found|
|4|8 → 3 → 6|Not found|
|6|8 → 3 → 6|Found|
|7|8 → 3 → 6|Not found|
|8|8|Found|
|9|8 → 10 → 9|Found|
|10|8 → 10|Found|
|13|8 → 10 → 14|Not found|
|14|8 → 10 → 14|Found|

The table traces targets that are present and absent. At each node, smaller means go left; larger means go right; equality means found.

```python
def search_bst(root, target):
    curr = root
    while curr:
        if target == curr.val:
            return curr
        if target < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None
```

```python
def search_bst_recursive(root, target):
    if not root or root.val == target:
        return root
    if target < root.val:
        return search_bst_recursive(root.left, target)
    return search_bst_recursive(root.right, target)
```

Both O(h) time; iterative O(1) auxiliary space, recursive O(h).

#### Example 2: Insert into BST (LC 701)

```python
def insert_into_bst(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_into_bst(root.left, val)
    elif val > root.val:
        root.right = insert_into_bst(root.right, val)
    return root
```

![Figure 25](images/Binary_Tree_BST_Python_Guide/figure-25.png)

**Figure 25.** Insert 5: descend from 8 to 3 to 6, then attach 5 as the left child of 6.

Duplicates are ignored in this implementation. O(h) time and O(h) stack.

**Example 3: Minimum and maximum**

```python
def find_min(root):
    if not root:
        return None
    while root.left:
        root = root.left
    return root
def find_max(root):
    if not root:
        return None
    while root.right:
        root = root.right
    return root
```

![Figure 26](images/Binary_Tree_BST_Python_Guide/figure-26.png)

**Figure 26.** Minimum: follow left children to 1. Maximum: follow right children to 14.

O(h) time, O(1) auxiliary space.

#### Example 4: Delete a node in BST (LC 450)

Three deletion cases: no children, one child, and two children.

![Figure 27](images/Binary_Tree_BST_Python_Guide/figure-27.png)

**Figure 27.** Case 1: Delete leaf 3 by returning None.

![Figure 28](images/Binary_Tree_BST_Python_Guide/figure-28.png)

**Figure 28.** Case 2: Delete 3 by replacing it with its only child 4.

![Figure 29](images/Binary_Tree_BST_Python_Guide/figure-29.png)

**Figure 29.** Case 3: Replace 5 with its inorder successor 6, then delete the original 6.

```python
def delete_node(root, key):
    if not root:
        return None
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        # Case 1 and Case 2
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        # Case 3: Find inorder successor
        successor = root.right
        while successor.left:
            successor = successor.left
        root.val = successor.val
        root.right = delete_node(root.right, successor.val)
    return root
```

```python
root = delete_node(root, 5)
```

Capture the returned root. Deletion can replace it. O(h) time and O(h) stack.

|**Operation**|**Balanced BST**|**Skewed BST**|
|---|---|---|
|Search|O(log n)|O(n)|
|Insert|O(log n)|O(n)|
|Delete|O(log n)|O(n)|
|Minimum|O(log n)|O(n)|
|Maximum|O(log n)|O(n)|
|Traversal|O(n)|O(n)|

![Figure 30](images/Binary_Tree_BST_Python_Guide/figure-30.png)

**Figure 30.** Worst-case node comparisons: minimally tall BST versus completely skewed BST.

AVL and Red-Black trees maintain O(log n) height through additional balancing operations.

### Pattern 10 — BST validation using range constraints

Medium · Important. LC 98 — Validate Binary Search Tree. Checking only immediate children is insufficient.

![Figure 31](images/Binary_Tree_BST_Python_Guide/figure-31.png)

**Figure 31.** Invalid BST: 6 is smaller than its parent 15 but violates the root’s lower bound of 10.

Every node must satisfy all inherited ancestor constraints.

![Figure 32](images/Binary_Tree_BST_Python_Guide/figure-32.png)

**Figure 32.** Each subtree inherits exclusive lower and upper bounds.

```python
def is_valid_bst(root):
    def dfs(node, low, high):
        if not node:
            return True
        if not low < node.val < high:
            return False
        return (dfs(node.left, low, node.val)
                and dfs(node.right, node.val, high))
    return dfs(root, float("-inf"), float("inf"))
```

#### Alternative: Inorder validation

A strict BST produces a strictly increasing inorder traversal.

```python
def is_valid_bst_inorder(root):
    stack = []
    curr = root
    prev = float("-inf")
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        if curr.val <= prev:
            return False
        prev = curr.val
        curr = curr.right
    return True
```

Both O(n) time, O(h) stack, assuming finite numeric values and no duplicates. Use range validation for inherited constraints, inorder for sorted order.

### Pattern 11 — BST inorder and ordered statistics

Medium · Important. Inorder traversal of a BST produces a sorted sequence.

#### Example 1: Kth smallest (LC 230)

![Figure 33](images/Binary_Tree_BST_Python_Guide/figure-33.png)

**Figure 33.** Inorder sequence with ranks: k = 3 yields 6.

`def kth_smallest(root, k): stack = [] curr = root while curr or stack: while curr: stack.append(curr) curr = curr.left curr = stack.pop() k -= 1 if k == 0: return curr.val curr = curr.right raise ValueError("k is outside the valid range")` Assume positive k. Time O(h + k), auxiliary space O(h). Kth largest: reverse inorder (Right → Root → Left).

#### Example 2: Minimum absolute difference (LC 530)

The minimum difference in sorted data occurs between adjacent values.

```python
def get_minimum_difference(root):
    prev = None
    best = float("inf")
    def dfs(node):
        nonlocal prev, best
        if not node:
            return
        dfs(node.left)
        if prev is not None:
            best = min(best, node.val - prev)
        prev = node.val
        dfs(node.right)
    dfs(root)
    return best
```

Assume at least two nodes. O(n) time, O(h) auxiliary space.

#### Example 3: BST iterator (LC 173)

Maintain a stack and lazily produce the next smallest value.

```python
class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._push_left(root)
    def _push_left(self, node):
        while node:
            self.stack.append(node)
            node = node.left
    def next(self):
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val
    def hasNext(self):
        return bool(self.stack)
```

|**Operation**|**Complexity**|
|---|---|
|Initialization|O(h)|
|next()|O(1) amortized|
|next() worst case|O(h)|
|hasNext()|O(1)|
|Space|O(h)|

Every node is pushed and popped exactly once over a complete traversal.

**Pattern 12 — BST pruning and ancestor relationships**

Easy → Medium. Ordering tells us which subtrees to skip.

**Example 1: Lowest common ancestor in BST (LC 235)**

![Figure 34](images/Binary_Tree_BST_Python_Guide/figure-34.png)

**Figure 34.** Both targets 0 and 4 lie left of 6; their paths split at 2 (LCA).

```python
def lowest_common_ancestor_bst(root, p, q):
    curr = root
    while curr:
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right
        else:
            return curr
    return None
```

Assume both targets exist and BST values are unique. O(h) time, O(1) auxiliary space.

#### Example 2: Range sum of BST (LC 938)

```python
def range_sum_bst(root, low, high):
    if not root:
        return 0
    if root.val < low:
        return range_sum_bst(root.right, low, high)
    if root.val > high:
        return range_sum_bst(root.left, low, high)
    return (root.val + range_sum_bst(root.left, low, high)
                     + range_sum_bst(root.right, low, high))
```

![Figure 35](images/Binary_Tree_BST_Python_Guide/figure-35.png)

**Figure 35.** Range [8, 15]: 10 + 13 + 15 = 38. Node 3 is skipped entirely.

O(n) worst case; more precisely O(h + k), k = number of matching nodes. O(h) auxiliary space.

#### Example 3: Inorder successor

Find the smallest value strictly greater than p.val.

```python
def inorder_successor(root, p):
    successor = None
    while root:
        if root.val > p.val:
            successor = root
            root = root.left
        else:
            root = root.right
    return successor
```

O(h) time, O(1) auxiliary space. Always ask if ordering lets you avoid a subtree.

## Part V — Advanced binary tree patterns

**Pattern 13 — Tree construction using divide and conquer**

Medium · Important. Use traversal order to locate roots and split subtrees.

**Example 1: Preorder + inorder (LC 105)**

Preorder gives the root; inorder identifies the left and right subtrees.

![Figure 36](images/Binary_Tree_BST_Python_Guide/figure-36.png)

**Figure 36.** Root 3 splits inorder into [9] and [15, 20, 7]; reconstruct recursively.

```python
def build_from_preorder_inorder(preorder, inorder):
    index_map = {val: i for i, val in enumerate(inorder)}
    pre_index = 0
    def build(left, right):
        nonlocal pre_index
        if left > right:
            return None
        root_val = preorder[pre_index]
        pre_index += 1
        root = TreeNode(root_val)
        mid = index_map[root_val]
        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)
        return root
    return build(0, len(inorder) - 1)
```

O(n) time, O(n) hashmap plus O(h) recursion. Assumes valid traversals and unique values. The hashmap avoids repeated searches.

|**Traversals given**|**Unique reconstruction?**|
|---|---|
|Preorder + inorder|Yes|

|**Traversals given**|**Unique reconstruction?**|
|---|---|
|Postorder + inorder|Yes|
|Preorder + postorder|Not generally|
|Inorder alone|No|
|Preorder alone|Not generally|
|BST preorder alone|Yes|

For postorder + inorder, process postorder backward, building right subtree before left.

#### Example 2: Sorted array to balanced BST (LC 108)

Choose the midpoint as root, then recursively construct both halves.

![Figure 37](images/Binary_Tree_BST_Python_Guide/figure-37.png)

**Figure 37.** Repeated midpoint selection builds a height-balanced BST.

```python
def sorted_array_to_bst(nums):
    def build(left, right):
        if left > right:
            return None
        mid = (left + right) // 2
        root = TreeNode(nums[mid])
        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)
        return root
    return build(0, len(nums) - 1)
```

O(n) time, O(log n) stack, excluding output. Combines binary-search midpoint with recursion.

### Pattern 14 — Serialization and deserialization

Hard · LC 297. Encode a tree for storage or transmission and reconstruct its exact shape. Preserve missing children.

![Figure 38](images/Binary_Tree_BST_Python_Guide/figure-38.png)

**Figure 38.** Preorder serialization. # marks each missing child so the exact shape can be recovered.

```python
class Codec:
    def serialize(self, root):
        values = []
        def dfs(node):
            if not node:
                values.append("#")
                return
            values.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(values)
    def deserialize(self, data):
        values = iter(data.split(","))
        def build():
            val = next(values)
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node
        return build()
```

```python
codec = Codec()
data = codec.serialize(root)
restored = codec.deserialize(data)
```

For n nodes: n values, n + 1 null markers. O(n) time and O(n) storage for encoding, O(h) recursion; decoding creates n nodes. Assumes valid integer serialization.

### Pattern 15 — Prefix sum on trees

Medium → Hard · Important. LC 437 — Path Sum III. Count downward paths summing to a target, starting and ending anywhere.

Root-to-leaf DFS is insufficient; negative values may appear. Starting DFS at every node is O(n²) worst case. With current prefix S and target K, a valid prior prefix is S − K.

![Figure 39](images/Binary_Tree_BST_Python_Guide/figure-39.png)

**Figure 39.** Subtract an earlier root prefix to isolate a downward path sum.

```python
def count_path_sum(root, target):
    prefix = {0: 1}
    def dfs(node, current_sum):
        if not node:
            return 0
        current_sum += node.val
        count = prefix.get(current_sum - target, 0)
        prefix[current_sum] = prefix.get(current_sum, 0) + 1
        count += dfs(node.left, current_sum)
        count += dfs(node.right, current_sum)
        # Backtrack
        prefix[current_sum] -= 1
        if prefix[current_sum] == 0:
            del prefix[current_sum]
        return count
    return dfs(root, 0)
```

The hashmap must contain only prefixes on the current branch. Remove the prefix when leaving a node so siblings cannot use it.

|**Operation**|**Purpose**|
|---|---|
|prefix = {0: 1}|Count paths starting at root|
|Update current sum|Extend prefix|
|Lookup current sum − target|Find valid paths|
|Increment frequency|Available to descendants|
|Decrement frequency|Undo on return|

O(n) expected time; O(h) auxiliary space when zero-count keys are deleted. Combines hashing, prefix sums and backtracking.

### Pattern 16 — Treating a tree as an undirected graph

Medium → Hard. Add parent references when paths must move upward as well as downward.

**Example: All nodes distance K (LC 863)**

![Figure 40](images/Binary_Tree_BST_Python_Guide/figure-40.png)

**Figure 40.** Target = 5, K = 2. Nodes [7, 4, 1] are exactly two edges away; reaching 1 requires moving upward.

Create parent pointers, perform BFS from the target, and use a visited set to prevent revisiting nodes. `def distance_k(root, target, k): if not root or not target or k < 0: return [] parent = {root: None} stack = [root] while stack: node = stack.pop() if node.left: parent[node.left] = node stack.append(node.left) if node.right: parent[node.right] = node stack.append(node.right) if target not in parent: return [] queue = deque([(target, 0)]) visited = {target} result = [] while queue: node, dist = queue.popleft() if dist == k: result.append(node.val) continue for neighbor in (node.left, node.right, parent[node]): if neighbor and neighbor not in visited: visited.add(neighbor) queue.append((neighbor, dist + 1)) return result`

O(n) time and O(n) space. Also useful for distances and spreading processes.

### Pattern 17 — Tree dynamic programming

Medium → Hard. If each node has multiple possible states, return multiple values describing the subtree.

#### Example: House Robber III (LC 337)

Select nodes to maximize total value without selecting a parent and its immediate child together. For each node calculate skip and take.

**Take** = node.val + left_skip + right_skip. **Skip** = max(left_skip, left_take) + max(right_skip, right_take).

![Figure 41](images/Binary_Tree_BST_Python_Guide/figure-41.png)

**Figure 41.** Optimal selection: 3 + 3 + 1 = 7. Green nodes are not adjacent.

```python
def rob(root):
    def dfs(node):
        if not node:
            return 0, 0
        left_skip, left_take = dfs(node.left)
        right_skip, right_take = dfs(node.right)
        take = node.val + left_skip + right_skip
        skip = max(left_skip, left_take) + max(right_skip, right_take)
        return skip, take
    return max(dfs(root))
```

#### General tree DP template

```python
def dfs(node):
    if not node:
        return BASE_STATES
    left_states = dfs(node.left)
    right_states = dfs(node.right)
    state_a = calculate_a(node, left_states, right_states)
    state_b = calculate_b(node, left_states, right_states)
    return state_a, state_b
```

O(n) time, O(h) auxiliary space. Other examples: Binary Tree Cameras, Longest ZigZag Path, Maximum Sum BST in Binary Tree.

### Pattern 18 — Morris traversal (constant auxiliary space)

Advanced · Optional. Temporarily create links between nodes to eliminate the explicit stack.

When a node has a left subtree, connect its inorder predecessor’s right pointer back to the current node. Remove the link when returning from that subtree.

![Figure 42](images/Binary_Tree_BST_Python_Guide/figure-42.png)

**Figure 42.** Node 3 temporarily points back to its inorder successor, node 4.

```python
def morris_inorder(root):
    curr = root
    result = []
    while curr:
        if not curr.left:
            result.append(curr.val)
            curr = curr.right
        else:
            pred = curr.left
            while pred.right and pred.right is not curr:
                pred = pred.right
            if not pred.right:
                pred.right = curr
                curr = curr.left
            else:
                pred.right = None
                result.append(curr.val)
                curr = curr.right
    return result
```

O(n) time, O(1) auxiliary space excluding output. Temporarily mutates the tree; normal completion restores it. Learn recursive and iterative DFS first.

## Part VI — How to recognize the correct pattern

### 10. Master decision-making flowchart

![Figure 43](images/Binary_Tree_BST_Python_Guide/figure-43.png)

**Figure 43.** Decision heuristic for selecting a tree pattern. The first applicable pattern is a starting point, not a rigid rule.

### 11. Keyword-to-pattern mapping

|**When a problem mentions…**|**Think about…**|
|---|---|
|Maximum depth|Bottom-up DFS|
|Minimum depth|BFS|
|Height-balanced|Bottom-up DFS|
|Diameter|Global answer + height|
|Maximum path sum|Global answer + gain|
|Root-to-leaf|Top-down DFS|
|All paths|Backtracking|
|Downward target-sum paths|Prefix sum + hashmap|
|Ancestor constraints|Top-down state|
|Lowest common ancestor|Recursive DFS|
|Same tree|Parallel DFS|
|Mirror / symmetry|Cross-subtree comparison|
|Invert / flatten|Tree transformation|
|Level order|BFS|
|Side view|BFS / DFS with depth|
|Kth smallest in BST|Inorder|
|Kth largest in BST|Reverse inorder|
|Valid BST|Lower and upper bounds|
|BST search|Ordered branching|
|BST range queries|BST pruning|
|Reconstruct from traversals|Divide and conquer|
|Encode / decode|Serialization|
|Distance from target|Parent mapping + BFS|
|Choose or skip nodes|Tree DP|
|Constant traversal space|Morris traversal|

### 12. Five questions to ask before coding

1. What does my recursive function represent? Define exactly what dfs(node) returns.

2. What is the base case? What does an empty node return?

3. What information do I need from children: height, sum, boolean status, path gain or multiple states?

4. What information do I return to the parent? It may differ from the global result.

5. Do I need additional state: global answer, hashmap, current path, bounds or inherited values?

#### Applying the framework to diameter

|**Question**|**Answer**|
|---|---|
|Function meaning|Return subtree height|
|Base case|Empty = 0|
|Child information|Left and right heights|
|Return to parent|1 + maximum child height|
|Additional state|Maximum L + R encountered|

Clear recursive reasoning is more valuable than memorizing finished code.

## Part VII — Complexity analysis

### 13. Understanding time and space

|**Symbol**|**Meaning**|
|---|---|
|n|Number of nodes|
|h|Height|
|w|Maximum width|
|k|Requested or matching elements|
|m|Nodes in a second tree|
|L|Total values in returned paths|

#### Recursion space depends on height

![Figure 44](images/Binary_Tree_BST_Python_Guide/figure-44.png)

**Figure 44.** Both trees contain seven nodes; their recursive stack depths differ.

#### DFS vs. BFS space

![Figure 45](images/Binary_Tree_BST_Python_Guide/figure-45.png)

**Figure 45.** Perfect binary trees: DFS height versus BFS maximum level width, in nodes.

For a perfect tree, DFS uses O(log n) auxiliary space while BFS uses O(n). For a skewed tree, recursive DFS uses O(n), while BFS uses O(1).

### 14. Master complexity table

|**Algorithm**|**Time**|**Auxiliary space**|
|---|---|---|
|Recursive DFS|O(n)|O(h)|
|Iterative DFS|O(n)|O(h)|
|BFS|O(n)|O(w)|
|Maximum depth|O(n)|O(h)|
|Balanced tree check|O(n)|O(h)|
|Diameter|O(n)|O(h)|
|Maximum path sum|O(n)|O(h)|
|Path sum existence|O(n)|O(h)|
|All matching paths|O(n + L)|O(h)|
|LCA — binary tree|O(n)|O(h)|
|LCA — BST, iterative|O(h)|O(1)|
|BST search, iterative|O(h)|O(1)|
|BST insertion, recursive|O(h)|O(h)|
|BST deletion, recursive|O(h)|O(h)|
|Validate BST|O(n)|O(h)|
|Kth smallest|O(h + k)|O(h)|
|BST range sum|O(h + k)|O(h)|
|Tree reconstruction|O(n)|O(n)|
|Serialization|O(n)|O(n)|
|Prefix sum paths|O(n) expected|O(h)|
|Nodes distance K|O(n)|O(n)|
|Tree DP|O(n)|O(h)|
|Morris traversal|O(n)|O(1)|

Auxiliary space excludes returned output unless noted.

## Part VIII — Common mistakes and pitfalls

### 15. Mistakes to avoid

#### 1. Forgetting the base case

An empty tree must return the problem-specific base value.

```python
# Incorrect: no empty-node check
# Correct:
def dfs(node):
    if not node:
        return 0
    return 1 + max(dfs(node.left), dfs(node.right))
```

#### 2. Confusing height with diameter

Height is in nodes; diameter is in edges.

```python
height = 1 + max(left, right)
diameter_candidate = left + right
```

#### 3. Checking only immediate children for BST validity

Enforce inherited ancestor bounds or increasing inorder order.

#### 4. Forgetting backtracking

Without pop(), values remain in the next branch.

```python
path.append(node.val)
dfs(node.left)
dfs(node.right)
path.pop()  # Essential
```

#### 5. Saving a mutable path without copying

Save a snapshot, not the same list reference.

```python
# Incorrect: result.append(path)
result.append(path.copy())
```

#### 6. Using a list as a BFS queue

list.pop(0) is O(n); deque.popleft() is O(1).

```python
from collections import deque
queue = deque([root])
node = queue.popleft()
```

#### 7. Returning the wrong recursive value

Overall diameter differs from the height returned to a parent.

```python
# Incorrect: return left + right
diameter = max(diameter, left + right)
return 1 + max(left, right)
```

#### 8. Misidentifying leaf nodes

A leaf has neither child, not just one missing child.

```python
# Incorrect: if not node.left or not node.right:
if not node.left and not node.right:
```

#### 9. Assuming every BST search is O(log n)

Operations are O(h); only logarithmic height gives O(log n).

#### 10. Ignoring Python recursion limits

Deep skewed trees may raise RecursionError. Prefer iterative DFS when practical rather than blindly increasing the limit.

```python
import sys
print(sys.getrecursionlimit())
```

#### 11. Not reconnecting a modified subtree

Always capture a returned subtree root.

```python
# Incorrect: delete_node(root.left, key)
root.left = delete_node(root.left, key)
```

### 16. Edge cases to test

|**Case**|**Level-order input**|**Reason**|
|---|---|---|
|Empty|[]|Base cases|
|Single node|[1]|Leaf, zero-edge diameter|
|Left-skewed|[3, 2, None, 1]|Missing right children|
|Right-skewed|[1, None, 2, None, 3]|Missing left children|
|Negative values|[-5, -2, -8]|Path sums and initialization|
|Duplicate values|[2, 2, 2]|BST assumptions; identity|
|Unbalanced|[1, 2, None, 3, None, 4]|Worst-case height|
|Ancestor violation|[10, 5, 15, None, None, 6, 20]|Invalid BST despite local order|

Also test deleting the root, absent targets, repeated prefix sums, large values and single-node paths.

## Part IX — Essential Python templates for revision

### 17. Eight templates worth memorizing

#### Template 1. Bottom-up DFS

Height, count, sum, balance and subtree properties.

```python
def dfs(node):
    if not node:
        return BASE
    left = dfs(node.left)
    right = dfs(node.right)
    return combine(node.val, left, right)
```

#### Template 2. Top-down DFS

Inherited information, depth, ancestor constraints.

```python
def dfs(node, state):
    if not node:
        return
    state = update(state, node.val)
    dfs(node.left, state)
    dfs(node.right, state)
```

#### Template 3. Backtracking

Root-to-leaf paths and path enumeration.

```python
def dfs(node, path):
    if not node:
        return
    path.append(node.val)
    if not node.left and not node.right:
        result.append(path.copy())
    dfs(node.left, path)
    dfs(node.right, path)
    path.pop()
```

#### Template 4. Global optimization

Diameter, maximum path sum, longest path.

```python
def solve(root):
    best = INITIAL_VALUE
    def dfs(node):
        nonlocal best
        if not node:
            return BASE
        left = dfs(node.left)
        right = dfs(node.right)
        best = max(best, candidate(node, left, right))
        return extendable(node, left, right)
    dfs(root)
    return best
```

#### Template 5. Level-order BFS

Levels, views and minimum depth.

```python
def bfs(root):
    if not root:
        return []
    queue = deque([root])
    result = []
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
```

#### Template 6. BST ordered search

Eliminate unnecessary branches.

```python
def search(root, target):
    while root:
        if root.val == target:
            return root
        if target < root.val:
            root = root.left
        else:
            root = root.right
    return None
```

#### Template 7. Iterative inorder

Sorted order, kth smallest, iterator, adjacent values.

```python
def inorder(root):
    stack = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        # Process curr
        curr = curr.right
```

#### Template 8. Range constraints

BST validation and inherited bounds.

```python
def dfs(node, low, high):
    if not node:
        return True
    if not low < node.val < high:
        return False
    return (dfs(node.left, low, node.val)
            and dfs(node.right, node.val, high))
```

Uppercase names and helper functions in generic templates are placeholders; replace them with problem-specific logic.

## Part X — Practice roadmap

### 18. Curated problem list by pattern

50 problems organized by learning stage. Check off each after solving independently. E = Easy, M = Medium, H = Hard.

**Stage 1 — Fundamentals and traversal**

|**Done**|**LC #**|**Problem**|**Level**|
|---|---|---|---|
|[ ]|104|Maximum Depth of Binary Tree|E|
|[ ]|144|Binary Tree Preorder Traversal|E|
|[ ]|94|Binary Tree Inorder Traversal|E|
|[ ]|145|Binary Tree Postorder Traversal|E|
|[ ]|100|Same Tree|E|
|[ ]|101|Symmetric Tree|E|
|[ ]|226|Invert Binary Tree|E|
|[ ]|111|Minimum Depth of Binary Tree|E|
|[ ]|110|Balanced Binary Tree|E|
|[ ]|102|Binary Tree Level Order Traversal|M|

**Stage 2 — Paths and subtree patterns**

|**Done**|**LC #**|**Problem**|**Level**|
|---|---|---|---|
|[ ]|112|Path Sum|E|
|[ ]|113|Path Sum II|M|
|[ ]|257|Binary Tree Paths|E|
|[ ]|543|Diameter of Binary Tree|E|
|[ ]|1448|Count Good Nodes in Binary Tree|M|
|[ ]|129|Sum Root to Leaf Numbers|M|
|[ ]|236|Lowest Common Ancestor of a Binary Tree|M|
|[ ]|572|Subtree of Another Tree|E|
|[ ]|814|Binary Tree Pruning|M|
|[ ]|124|Binary Tree Maximum Path Sum|H|

**Stage 3 — Binary search trees**

|**Done**|**LC #**|**Problem**|**Level**|
|---|---|---|---|
|[ ]|700|Search in a Binary Search Tree|E|
|[ ]|701|Insert into a Binary Search Tree|M|
|[ ]|450|Delete Node in a BST|M|
|[ ]|98|Validate Binary Search Tree|M|
|[ ]|230|Kth Smallest Element in a BST|M|
|[ ]|235|Lowest Common Ancestor of a BST|M|
|[ ]|530|Minimum Absolute Difference in BST|E|
|[ ]|938|Range Sum of BST|E|
|[ ]|173|Binary Search Tree Iterator|M|
|[ ]|108|Convert Sorted Array to Binary Search Tree|E|

**Stage 4 — Intermediate and advanced**

|**Done**|**LC #**|**Problem**|**Level**|
|---|---|---|---|
|[ ]|103|Binary Tree Zigzag Level Order Traversal|M|
|[ ]|199|Binary Tree Right Side View|M|
|[ ]|637|Average of Levels in Binary Tree|E|
|[ ]|105|Construct Binary Tree from Preorder and Inorder|M|
|[ ]|106|Construct Binary Tree from Inorder and Postorder|M|
|[ ]|114|Flatten Binary Tree to Linked List|M|
|[ ]|437|Path Sum III|M|
|[ ]|863|All Nodes Distance K in Binary Tree|M|
|[ ]|337|House Robber III|M|
|[ ]|297|Serialize and Deserialize Binary Tree|H|

**Stage 5 — Mastery challenges**

|**Done**|**LC #**|**Problem**|**Level**|
|---|---|---|---|
|[ ]|222|Count Complete Tree Nodes|E|
|[ ]|662|Maximum Width of Binary Tree|M|
|[ ]|687|Longest Univalue Path|M|
|[ ]|958|Check Completeness of a Binary Tree|M|
|[ ]|987|Vertical Order Traversal of a Binary Tree|H|
|[ ]|968|Binary Tree Cameras|H|
|[ ]|1373|Maximum Sum BST in Binary Tree|H|
|[ ]|1372|Longest ZigZag Path in a Binary Tree|M|
|[ ]|2385|Amount of Time for Binary Tree to Be Infected|M|
|[ ]|652|Find Duplicate Subtrees|M|

### 19. Recommended learning order

|**Day**|**Focus**|**Topics**|
|---|---|---|
|1|Fundamentals and traversal|Preorder, inorder, postorder, iterative DFS, BFS|
|2|Recursive thinking|Depth, balance, same tree, symmetry, inversion|
|3|Paths and optimization|Path Sum I & II, diameter, LCA, max path sum|
|4|BST fundamentals|Search, insert, delete, validate, range sum|
|5|Ordered traversal and construction|Kth smallest, iterator, sorted array, reconstruction|
|6|Advanced combinations|Prefix sums, parent mapping, DP, serialization|
|7|Revision and mixed practice|Reimplement templates; solve unfamiliar problems|

A seven-day first pass is suggested, not a requirement to finish all 50 in one week.

#### Problem-solving routine

1. Identify the pattern before coding.

2. Draw a small example tree.

3. Define exactly what the recursive function returns.

4. Write the base case.

5. Implement child-to-parent or parent-to-child logic.

6. Dry-run manually.

7. Analyze time and auxiliary space.

##### 8. Reimplement later without notes.

## Part XI — Final revision cheat sheet

### 20. Binary Tree / BST at a glance

|**Technique**|**Time**|**Auxiliary space**|
|---|---|---|
|DFS|O(n)|O(h)|
|BFS|O(n)|O(w)|
|Balanced BST search|O(log n)|O(1) iterative|
|Worst-case BST search|O(n)|O(1) iterative|

![Figure 46](images/Binary_Tree_BST_Python_Guide/figure-46.png)

**Figure 46.** Traversal orders; highlighted position shows when the root is processed.

|**Essential formula**|**Expression**|
|---|---|
|Maximum depth|1 + max(L, R)|
|Total node count|1 + L + R|
|Diameter candidate|L + R|
|Balanced condition|\|L − R\| ≤ 1|
|Max path sum candidate (nonnegative gains)|node.val + L + R|
|BST ordering|low < node.val < high|
|Prefix sum lookup|current_sum − target|

|**Technique**|**Remember**|
|---|---|
|Top-down|Pass information|
|Bottom-up|Return information|
|Backtracking|Choose, explore, undo|
|BFS|One level at a time|

|**Technique**|**Remember**|
|---|---|
|BST search|Eliminate one subtree|
|Inorder BST|Sorted sequence|
|Tree DP|Return multiple states|

### 21. Self-assessment quiz

Choose an answer before reading the answer key.

#### 1. You need the height of each subtree before processing its parent. Which pattern?

- A. Level-order BFS

- B. Bottom-up DFS

- C. Top-down DFS

- D. BST search

#### 2. Find the fifth smallest value in a BST. Which traversal?

- A. Preorder

- B. Postorder

C. Inorder

- D. Level order

#### 3. Count all downward paths summing to K, regardless of start. Which pattern?

- A. Binary search

- B. Prefix sum + hashmap

- C. Ordinary root-to-leaf DFS

- D. Level averages

#### 4. For diameter, what does the helper return to its parent?

- A. Global diameter

- B. Left height + right height

- C. 1 + max(left height, right height)

- D. Node depth

#### 5. Find all nodes K edges from an arbitrary target. What technique?

- A. Inorder

- B. BST bounds

- C. Parent mapping + BFS

- D. Postorder alone

#### 6. Worst-case search time in an ordinary unbalanced BST?

A. O(1)

B. O(log n)

C. O(n log n)

D. O(n)

#### 7. Selecting a node prevents selecting children. Best technique?

A. Tree DP with take/skip states

B. Level order only

C. Morris traversal

D. BST validation

#### 8. When saving a mutable path during backtracking, what should you do?

A. Append same reference

B. Append path.copy()

C. Clear immediately

D. Sort path

#### Answer key

|**#**|**Answer**|**Explanation**|
|---|---|---|
|1|B. Bottom-up DFS|Bottom-up DFS obtains both child results before combining at the<br>parent.|
|2|C. Inorder|Inorder visits BST values in increasing order.|
|3|B. Prefix sum + hashmap|Prefix sums plus backtracking count paths starting at any ancestor.|
|4|C. 1 + max(left height, right height)|Only one downward branch can extend upward.|
|5|C. Parent mapping + BFS|Parent mapping enables upward movement; BFS explores by distance.|
|6|D. O(n)|A completely skewed BST may require every node.|
|7|A. Tree DP with take/skip states|Tree DP stores optimal results for each state.|
|8|B. Append path.copy()|Copying preserves the path despite later modifications.|

### 22. Final mental model

Every subtree is itself a smaller tree problem.

![Figure 47](images/Binary_Tree_BST_Python_Guide/figure-47.png)

**Figure 47.** Divide and conquer: define the subproblem, solve both children, combine, and return.

|**Priority**|**Pattern**|
|---|---|
|1|Recursive DFS traversals|
|2|Bottom-up and top-down DFS|
|3|Level-order BFS|
|4|Path tracking and backtracking|
|5|Global optimization|
|6|BST search and inorder|
|7|BST range validation|
|8|Lowest common ancestor|
|9|Tree construction|
|10|Prefix sum and tree DP|

Scope: general algorithmic problem-solving and coding interviews. Strict BST examples assume unique finite numeric values; heights generally count nodes, diameters count edges. Self-balancing rotations, AVL, Red-Black and segment trees are separate advanced topics.

**Goal:** recognize the underlying pattern, choose an appropriate recursive or iterative template, and adapt it without memorizing the exact solution.
