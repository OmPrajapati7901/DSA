#### DATA STRUCTURES & ALGORITHMS / PYTHON

# Linked List Technique in Python

A comprehensive, structured, pattern-based guide for coding interviews and problem-solving.

This report develops 15 reusable linked list patterns, from traversal and pointer manipulation to merge sort and LRU cache design. It includes worked examples, complexity analysis, diagrams, practice problems, and a revision guide.

### Contents

|**Foundations**|**Patterns and revision**|
|---|---|
|1. What is a linked list?|6. Patterns in depth (1–15)|
|2. Types of linked lists|7. Pattern recognition|
|3. Array vs. linked list|8. Pattern combinations|
|4. Fundamental operations|9. Problem-solving framework|
|5. Master pattern classification|10. Common mistakes|
||11. Edge cases checklist|
||12. Complexity table|
||13. Python practice utilities|
||14. Practice problems|
||15. Seven-day roadmap|
||16. Revision cheat sheet|
||17. Knowledge assessment|
||18. Final mental model|

_Reading note: Examples are presented as step‐by‐step sequences, printable checklists and a quiz with an answer key. All numbered figures appear in order._

## 1. What is a linked list?

A linked list is a linear data structure consisting of individual objects called **nodes** . Each node contains data and a reference to the next node. Unlike arrays, linked lists do not require elements to be stored in contiguous memory locations.

![Figure 1](images/Linked_List_Technique_in_Python/figure-01.png)

**Figure 1.** A singly linked list containing four connected nodes.

**val:** stored value. **next:** reference to the next node. **head:** reference to the first node. **None:** marks the end.

#### Python implementation

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

```python
head = ListNode(10)
head.next = ListNode(20)
head.next.next = ListNode(30)
head.next.next.next = ListNode(40)
# 10 -> 20 -> 30 -> 40 -> None
```

## 2. Types of linked lists

![](images/Linked_List_Technique_in_Python/extra-p002-09.png)

_Singly: forward only. Doubly: previous and next references. Circular: the last node points back to the first._

Most interview problems use singly linked lists. Doubly linked lists are useful for cache design and constant-time removal of known nodes.

## 3. Array vs. linked list

|**Operation**|**Array / Python list**|**Singly linked list**|
|---|---|---|
|Access by index|O(1)|O(n)|
|Search unsorted data|O(n)|O(n)|
|Insert at beginning|O(n)|O(1)|
|Delete first element|O(n)|O(1)|
|Insert after known node|O(n) worst case|O(1)|
|Delete after known node|O(n) worst case|O(1)|
|Append|O(1) amortized|O(1) with tail|
|Delete last element|O(1)|O(n)|
|Extra reference overhead|Lower|Higher|
|Random access|Yes|No|

![Figure 2](images/Linked_List_Technique_in_Python/figure-02.png)

**Figure 2.** Traversal cost grows linearly; operations on already-known node references can remain constant. Illustrative operation counts.

Linked lists allow structural modification without shifting elements. Finding the location to modify may still require O(n) time.

## 4. Fundamental linked list operations

#### 4.1 Traversal

```python
def traverse(head):
    curr = head
    while curr:
        print(curr.val)
        curr = curr.next
```

#### 4.2 Insert at the beginning

```python
def insert_front(head, val):
    node = ListNode(val)
    node.next = head
    return node
```

**Complexity:** O(1) time and space.

#### 4.3 Insert at the end

```python
def insert_end(head, val):
    node = ListNode(val)
    if not head:
        return node
    curr = head
    while curr.next:
        curr = curr.next
    curr.next = node
    return head
```

**Complexity:** O(n) time, or O(1) if a tail reference is maintained.

#### 4.4 Delete a node by value

```python
def delete_value(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
            break
        curr = curr.next
    return dummy.next
```

**Complexity:** O(n) time, O(1) auxiliary space. Deletes the first occurrence.

![Figure 3](images/Linked_List_Technique_in_Python/figure-03.png)

**Figure 3.** Deletion redirects a reference around the target node.

## 5. Master pattern classification

Most interview problems can be solved using one or a combination of these patterns.

|**Pattern**|**When to use**|**Classic problem**|
|---|---|---|
|1. Traversal and counting|Search, count, inspect|Middle of Linked List|
|2. Dummy node|Insertion, deletion, building|Remove Linked List Elements|
|3. In-place reversal|Reverse connections|Reverse Linked List|
|4. Fast and slow|Middle, cycle detection|Linked List Cycle|
|5. Fixed gap|Position from end|Remove Nth Node From End|
|6. Sorted merging|Combine ordered lists|Merge Two Sorted Lists|
|7. Split and reconnect|Reorder or partition|Reorder List|
|8. Sublist reversal|Reverse specific range|Reverse Linked List II|
|9. Group reversal|Reverse every k nodes|Reverse Nodes in k-Group|
|10. Pointer switching|Find shared nodes|Intersection of Two Linked Lists|
|11. Hashing and mapping|Track references|Copy List with Random Pointer|
|12. Arithmetic|Digit-by-digit calculations|Add Two Numbers|
|13. Divide and conquer|Sort a linked list|Sort List|
|14. Heap-based merging|Multiple sorted lists|Merge k Sorted Lists|
|15. DLL + hashing|Constant-time cache operations|LRU Cache|

## 6. Linked list patterns in depth

### Pattern 1: Traversal and counting

Move through the list one node at a time until the desired condition is satisfied or the end is reached. Use for length, search, counting occurrences, minimum/maximum, or comparison.

#### General template

```python
curr = head
while curr:
    # Process current node
    curr = curr.next
```

#### Example: Find the length

```python
def get_length(head):
    length = 0
    while head:
        length += 1
        head = head.next
    return length
```

|**Iteration**|**Current node**|**Length**|
|---|---|---|
|Initial|10|0|
|1|10|1|
|2|20|2|
|3|30|3|
|4|40|4|
|End|None|4|

**Complexity:** O(n) time, O(1) auxiliary space.

**Recognition rule: If only inspecting nodes without changing connections, start with traversal.**

### Pattern 2: Dummy node (sentinel node)

Create a temporary predecessor before the head to avoid special cases involving the first node. Use for deleting, inserting, merging, partitioning and reversing a range that begins at the head.

![Figure 4](images/Linked_List_Technique_in_Python/figure-04.png)

**Figure 4.** A dummy node provides a stable predecessor even when the original head is removed.

#### General template

```python
dummy = ListNode(0, head)
curr = dummy
while curr.next:
    if condition(curr.next):
        curr.next = curr.next.next
    else:
        curr = curr.next
return dummy.next
```

#### Example: Remove Linked List Elements — 203

Remove every node with value val.

```python
def removeElements(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next
```

```text
Input: 6 -> 1 -> 6 -> 2 -> 6   Target: 6
Dummy -> 6 -> 1 -> 6 -> 2 -> 6
Dummy -> 1 -> 6 -> 2 -> 6
Dummy -> 1 -> 2 -> 6
Dummy -> 1 -> 2
Output: 1 -> 2
```

**Complexity:** O(n) time, O(1) auxiliary space.

Do not advance curr immediately after deletion; consecutive matches may be skipped.

**Recognition rule: Whenever the head might change, consider a dummy node.**

### Pattern 3: In-place linked list reversal

Reverse each next reference using three pointers.

|**Pointer**|**Purpose**|
|---|---|
|prev|Previously processed node|
|curr|Currently processed node|
|nxt|Saved unprocessed remainder|

#### Template / Reverse Linked List — 206

```python
def reverseList(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

![Figure 5](images/Linked_List_Technique_in_Python/figure-05.png)

**Figure 5.** Each iteration reverses one reference while preserving the remainder. All five states are shown.

|**Iteration**|**Reversed portion (prev)**|**Unprocessed (curr)**|
|---|---|---|
|Initial|None|1 → 2 → 3 → 4|
|1|1|2 → 3 → 4|
|2|2 → 1|3 → 4|
|3|3 → 2 → 1|4|
|4|4 → 3 → 2 → 1|None|

**Complexity:** O(n) time, O(1) auxiliary space.

#### Recursive alternative

```python
def reverseList(head):
    if not head or not head.next:
        return head
    new_head = reverseList(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

**Complexity:** O(n) time, O(n) stack space. Iterative is preferable for long lists in Python.

Memorize the order: save nxt, reverse curr.next, advance prev, advance curr. **Recognition rule: Reversing node order calls for the three-pointer template.**

### Pattern 4: Fast and slow pointers (Floyd’s algorithm)

Use two pointers that move at different speeds: slow moves one node at a time; fast moves two. Also called the tortoise and hare technique.

#### General template

```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

#### Variation A: Middle of the Linked List — 876

```python
def middleNode(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

![Figure 6](images/Linked_List_Technique_in_Python/figure-06.png)

**Figure 6.** When fast reaches the end of an odd-length list, slow reaches the middle. S = slow; F = fast.

|**Iteration**|**Slow**|**Fast**|
|---|---|---|
|Initial|1|1|
|1|2|3|
|2|3|5|

Output: node 3. For even lengths, this returns the second middle; initialize fast = head.next for the first middle on a nonempty list.

#### Variation B: Linked List Cycle — 141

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

![Figure 7](images/Linked_List_Technique_in_Python/figure-07.png)

**Figure 7.** In a cyclic linked list, the faster pointer eventually catches the slower pointer.

If a cycle exists, the pointers meet inside it. Otherwise fast reaches None.

#### Variation C: Linked List Cycle II — 142

```python
def detectCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            finder = head
            while finder is not slow:
                finder = finder.next
                slow = slow.next
            return finder
    return None
```

Proof: let a be distance from head to cycle entrance, b the distance from entrance to meeting point, c cycle length, and k a positive integer. If slow has made extra laps, interpret b modulo c. At the meeting point, the distance difference is a multiple of c: a + b ≡ 0 (mod c). Equivalently, 2(a + b) = a + b + kc for an appropriate distance representation, giving a = kc − b. Moving one pointer from head and one from the meeting point at equal speed makes them meet at the entrance.

**Complexity:** O(n) time, O(1) auxiliary space for all three variations.

**Recognition rule: Middle, cycle, repeated traversal or splitting into halves suggests fast and slow pointers.**

### Pattern 5: Fixed-gap two pointers

Maintain a fixed distance between two pointers moving at the same speed. Locate a node relative to the end without first counting the list.

#### General template

```python
slow = fast = head
for _ in range(k):
    if not fast:
        return None
    fast = fast.next
while fast:
    slow = slow.next
    fast = fast.next
```

For positive k within the list length, slow is the kth node from the end.

#### Example: Remove Nth Node From End — 19

```python
def removeNthFromEnd(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

Assumes 1 ≤ n ≤ list length.

![Figure 8](images/Linked_List_Technique_in_Python/figure-08.png)

**Figure 8.** A gap of n + 1 positions leaves slow immediately before the node to delete.

|**Step**|**Slow**|**Fast**|
|---|---|---|
|Initialize|Dummy|Dummy|
|Create gap|Dummy|3|
|Move together|1|4|
|Move together|2|5|
|Move together|3|None|
|Delete|Bypass node 4|None|

Input: 1 → 2 → 3 → 4 → 5; n = 2. Output: 1 → 2 → 3 → 5.

**Complexity:** O(n) time, O(1) auxiliary space.

|**Feature**|**Fast and slow**|**Fixed gap**|
|---|---|---|
|Speeds|Different|Same|
|Initial position|Usually same|Separated by k|
|Distance|Changes|Remains constant|
|Main usage|Middle, cycle|Position from end|

**Recognition rule: “Kth from the end” suggests fixed-gap pointers.**

### Pattern 6: Merge two sorted linked lists

Compare current nodes, select the smaller, and append to the result. A dummy simplifies construction.

#### Example: Merge Two Sorted Lists — 21

```python
def mergeTwoLists(list1, list2):
    dummy = ListNode()
    tail = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
    tail.next = list1 if list1 else list2
    return dummy.next
```

![Figure 9](images/Linked_List_Technique_in_Python/figure-09.png)

**Figure 9.** Nodes from both inputs are reused to construct a sorted list.

|**List 1**|**List 2**|**Selected**|**Result**|
|---|---|---|---|
|1|2|1|1|
|3|2|2|1 → 2|

|**List 1**|**List 2**|**Selected**|**Result**|
|---|---|---|---|
|3|4|3|1 → 2 → 3|
|5|4|4|1 → 2 → 3 → 4|
|5|6|5|1 → 2 → 3 → 4 → 5|
|None|6|Remainder|1 → 2 → 3 → 4 → 5 → 6|

**Complexity:** O(m + n) time, O(1) auxiliary space.

Inputs are sorted, acyclic, and disjoint. The algorithm reuses their nodes.

**Recognition rule: Combining sorted lists suggests two moving pointers and a dummy result node.**

### Pattern 7: Split and reconnect

Break the list into smaller sections, process them independently, and reconnect them. Often combines fast/slow pointers, reversal and merging.

#### Variation A: Reorder List — 143

Transform L0 → L1 → … → Ln into L0 → Ln → L1 → Ln−1 → …

![Figure 10](images/Linked_List_Technique_in_Python/figure-10.png)

**Figure 10.** Find the middle, reverse the second half, and alternate nodes.

```python
def reorderList(head):
    if not head or not head.next:
        return
    # Find first-half end
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # Split
    second = slow.next
    slow.next = None
    # Reverse second half
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    # Merge alternately
    first, second = head, prev
    while second:
        temp1 = first.next
        temp2 = second.next
        first.next = second
        second.next = temp1
        first = temp1
        second = temp2
```

**Complexity:** O(n) time, O(1) auxiliary space; modifies original list in place.

#### Variation B: Palindrome Linked List — 234

Determine if a list reads the same forward and backward.

```text
Input: 1 -> 2 -> 3 -> 2 -> 1
First half:       1 -> 2 -> 3
Second half:      2 -> 1
Reversed second:  1 -> 2
Compare:          1 == 1, 2 == 2
Result: True
```

```python
def isPalindrome(head):
    if not head or not head.next:
        return True
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = reverseList(slow.next)
    slow.next = second
    p1, p2 = head, second
    result = True
    while p2:
        if p1.val != p2.val:
            result = False
            break
        p1 = p1.next
        p2 = p2.next
    # Restore original structure
    slow.next = reverseList(second)
    return result
```

Uses the iterative reverseList helper from Pattern 3.

**Complexity:** O(n) time, O(1) auxiliary space.

#### Variation C: Partition List — 86

Move all nodes smaller than x before nodes greater than or equal to x, preserving the relative order within each group.

```python
def partition(head, x):
    small_dummy = ListNode()
    large_dummy = ListNode()
    small = small_dummy
    large = large_dummy
    while head:
        nxt = head.next
        head.next = None
        if head.val < x:
            small.next = head
            small = small.next
        else:
            large.next = head
            large = large.next
        head = nxt
    small.next = large_dummy.next
    return small_dummy.next
```

![Figure 11](images/Linked_List_Technique_in_Python/figure-11.png)

**Figure 11.** Stable partitioning forms two separate chains and reconnects them.

**Complexity:** O(n) time, O(1) auxiliary space.

**Recognition rule: For reorganizing sections, identify where to split, how to process, and how to reconnect.**

### Pattern 8: Reverse a specific sublist

Maintain a reference to the node before the reversal range. Repeatedly move the node immediately after curr to the beginning of the range.

**Example: Reverse Linked List II — 92**

Input: [1, 2, 3, 4, 5], left = 2, right = 4. Output: [1, 4, 3, 2, 5].

![Figure 12](images/Linked_List_Technique_in_Python/figure-12.png)

**Figure 12.** Repeated head insertion reverses the selected range while preserving surrounding nodes.

```python
def reverseBetween(head, left, right):
    if left == right:
        return head
    dummy = ListNode(0, head)
    before = dummy
    for _ in range(left - 1):
        before = before.next
    curr = before.next
    for _ in range(right - left):
        nxt = curr.next
        curr.next = nxt.next
        nxt.next = before.next
        before.next = nxt
    return dummy.next
```

Three operations: detach the next node, point it to the beginning of the reversed section, and update the predecessor. curr stays fixed at the eventual tail.

**Complexity:** O(n) time, O(1) auxiliary space.

**Recognition rule: A specified reversal range suggests a dummy, range predecessor, and local reversal.**

### Pattern 9: Reverse nodes in groups

Process consecutive groups of size k; reverse only complete groups, retaining connections. An incomplete final group remains unchanged.

#### Example: Reverse Nodes in k-Group — 25

![Figure 13](images/Linked_List_Technique_in_Python/figure-13.png)

**Figure 13.** Only complete groups of three are reversed; remaining nodes keep their order.

```python
def reverseKGroup(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next
        prev = group_next
        curr = group_prev.next
        while curr is not group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        old_start = group_prev.next
        group_prev.next = kth
        group_prev = old_start
```

Assumes k ≥ 1. Initializing prev = group_next connects the old first node to the next group.

|**Reference**|**Purpose**|
|---|---|
|group_prev|Node before current group|
|kth|Last node of current group|
|group_next|First node after group|
|old_start|Original first node; becomes group tail|
|prev|Previous node during reversal|
|curr|Current node during reversal|

**Complexity:** O(n) time, O(1) auxiliary space. Each complete group is inspected and reversed only once. **Recognition rule: Establish group boundaries before modifying references.**

### Pattern 10: Pointer switching

Let each pointer traverse both lists to equalize their total traveled distance when lengths differ.

#### Example: Intersection of Two Linked Lists — 160

![Figure 14](images/Linked_List_Technique_in_Python/figure-14.png)

**Figure 14.** Two lists with different prefix lengths share exactly the same suffix nodes.

```python
def getIntersectionNode(headA, headB):
    a, b = headA, headB
    while a is not b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a
```

Let a and b be unique prefix lengths, c the shared suffix length. After switching, each pointer has traveled equal distances before the intersection: a + c + b = b + c + a. If there is no intersection, both eventually become None. Compare node identity (a is b), not equal values (a.val == b.val). Assumes acyclic lists.

**Complexity:** O(m + n) time, O(1) auxiliary space.

**Recognition rule: A shared suffix suggests pointer switching to remove length differences.**

### Pattern 11: Hashing and node mapping

Use a set or dictionary to track visited nodes or map original nodes to new ones. Useful for cycles, intersection and random-reference copies.

#### Variation A: Cycle detection with a hash set

```python
def hasCycle(head):
    seen = set()
    while head:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False
```

**Complexity:** O(n) average time, O(n) auxiliary space. Floyd’s algorithm is more space-efficient.

#### Variation B: Copy List with Random Pointer — 138

Each node has next and random references. Create a deep copy, preserving every relationship.

![Figure 15](images/Linked_List_Technique_in_Python/figure-15.png)

**Figure 15.** Each original node maps to a distinct clone, allowing next and random references to be reconstructed.

```python
class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random
```

```python
def copyRandomList(head):
    mapping = {None: None}
    curr = head
    # Create copies
    while curr:
        mapping[curr] = Node(curr.val)
        curr = curr.next
    # Connect copied references
    curr = head
    while curr:
        mapping[curr].next = mapping[curr.next]
        mapping[curr].random = mapping[curr.random]
        curr = curr.next
    return mapping[head]
```

|**Pass**|**Purpose**|
|---|---|
|First|Create a clone for each original node|
|Second|Reconstruct next and random references|

**Complexity:** O(n) average time, O(n) auxiliary space, excluding the copy.

#### Space-optimized alternative: Interweaving

```text
Original:    A -> B -> C
Interweaved: A -> A' -> B -> B' -> C -> C'
Assign:      A'.random = A.random.next
Separate:    A  -> B  -> C
             A' -> B' -> C'
```

```python
def copyRandomList(head):
    if not head:
        return None
    curr = head
    while curr:
        clone = Node(curr.val, curr.next)
        curr.next = clone
        curr = clone.next
    curr = head
    while curr:
        clone = curr.next
        if curr.random:
            clone.random = curr.random.next
        curr = clone.next
    curr = head
    clone_head = head.next
    while curr:
        clone = curr.next
        curr.next = clone.next
        clone.next = (
            curr.next.next if curr.next else None
        )
        curr = curr.next
    return clone_head
```

**Complexity:** O(n) time, O(1) auxiliary space excluding new nodes. Original is restored.

**Recognition rule: For arbitrary node relationships, start with hash mapping, then consider interweaving.**

### Pattern 12: Linked list arithmetic

Process corresponding nodes as digits, maintaining carry or borrow. A dummy node builds the result.

#### Example: Add Two Numbers — 2

Digits are stored in reverse order: 2 → 4 → 3 represents 342; 5 → 6 → 4 represents 465. The sum 807 is represented by 7 → 0 → 8.

**Formula:** total = d1 + d2 + carry; digit = total mod 10; carry = floor(total / 10).

![Figure 16](images/Linked_List_Technique_in_Python/figure-16.png)

**Figure 16.** Addition proceeds from the least significant digit, propagating carry to the next node.

```python
def addTwoNumbers(l1, l2):
    dummy = ListNode()
    curr = dummy
    carry = 0
    while l1 or l2 or carry:
        x = l1.val if l1 else 0
        y = l2.val if l2 else 0
        carry, digit = divmod(x + y + carry, 10)
        curr.next = ListNode(digit)
        curr = curr.next
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    return dummy.next
```

|**Digit 1**|**Digit 2**|**Carry in**|**Total**|**Result digit**|**Carry out**|
|---|---|---|---|---|---|
|2|5|0|7|7|0|
|4|6|0|10|0|1|
|3|4|1|8|8|0|

**Complexity:** O(max(m, n)) time, O(1) auxiliary space excluding O(max(m, n)) output nodes.

**Related: Add Two Numbers II (445).** For forward-order digits, use stacks or reverse both inputs, add, then reverse the result. Restore inputs if required.

**Recognition rule: Numbers stored in lists suggest digit processing, carry propagation and dummy-node construction.**

### Pattern 13: Divide and conquer (merge sort)

Linked lists suit merge sort because sorted chains can be merged by redirecting references rather than allocating temporary arrays.

#### Example: Sort List — 148

Split the list in half, recursively sort both halves, then merge them.

![Figure 17](images/Linked_List_Technique_in_Python/figure-17.png)

**Figure 17.** Merge sort divides the list into individual nodes and merges them in sorted order.

```python
def sortList(head):
    if not head or not head.next:
        return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    right = slow.next
    slow.next = None
    left = sortList(head)
    right = sortList(right)
    return mergeTwoLists(left, right)
```

Uses the iterative mergeTwoLists helper from Pattern 6. Each recursion level processes O(n) nodes and there are O(log n) levels. T(n) = 2T(n/2) + O(n) = O(n log n).

**Complexity:** O(n log n) time; O(log n) recursion stack. Bottom-up merge sort can achieve O(1) auxiliary space.

|**Algorithm**|**Time**|**Auxiliary space**|**Suitability**|
|---|---|---|---|
|Bubble sort|O(n²)|O(1)|Poor|
|Insertion sort|O(n²) worst case|O(1)|Small / nearly sorted lists|
|Top-down merge sort|O(n log n)|O(log n)|Excellent|
|Bottom-up merge sort|O(n log n)|O(1)|Excellent|

**Recognition rule: For efficient linked list sorting, merge sort is the natural choice.**

### Pattern 14: Merge k sorted linked lists using a heap

Use a min-heap to track the smallest available node among multiple sorted lists.

**Example: Merge k Sorted Lists — 23**

![Figure 18](images/Linked_List_Technique_in_Python/figure-18.png)

**Figure 18.** The heap maintains the current smallest candidate from each active list.

```python
def mergeKLists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        nxt = node.next
        tail.next = node
        tail = tail.next
        if nxt:
            heapq.heappush(heap, (nxt.val, i, nxt))
    return dummy.next
```

The list index i is a tie-breaker for equal values; otherwise Python may attempt to compare ListNode objects and raise TypeError. The heap has at most one candidate per input list.

**Complexity:** O(k + N log k) time for k ≥ 2, O(k) auxiliary space; N is total nodes.

|**Approach**|**Time**|**Auxiliary space**|
|---|---|---|
|Sequential merging|O(Nk + k)|O(1)|
|Collect values and sort|O(k + N log N)|O(N)|
|Min-heap|O(k + N log k)|O(k)|
|Balanced pairwise merging|O(k + N log k)|O(1) with in-place list-array updates|

Heaps are useful when sorted lists are processed incrementally; balanced pairwise merging is another efficient approach.

**Recognition rule: More than two sorted lists suggests a min-heap or divide and conquer.**

### Pattern 15: Doubly linked list + hashing

Combine a hash map for O(1) average lookup with a doubly linked list for O(1) removal and insertion of known nodes.

#### Example: LRU Cache — 146

LRU stands for Least Recently Used. At capacity, insertion of a new key evicts the least recently accessed item. Both get and put should be O(1) average.

![Figure 19](images/Linked_List_Technique_in_Python/figure-19.png)

**Figure 19.** The dictionary locates nodes directly, while the doubly linked list maintains recency order.

```python
class CacheNode:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
```

```python
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.left = CacheNode()
        self.right = CacheNode()
        self.left.next = self.right
        self.right.prev = self.left
    def _remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
    def _insert(self, node):
        # Insert before right sentinel (MRU)
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node
    def get(self, key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert(node)
        return node.val
    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            node.val = value
        else:
            node = CacheNode(key, value)
            self.cache[key] = node
        self._insert(node)
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self._remove(lru)
            del self.cache[lru.key]
```

Assumes nonnegative capacity.

#### LRU cache example (capacity = 3)

![Figure 20](images/Linked_List_Technique_in_Python/figure-20.png)

**Figure 20.** Accessing a key moves it to MRU; inserting into a full cache evicts LRU.

#### Dry run: capacity = 2

|**Operation**|**Cache order (LRU → MRU)**|**Result**|
|---|---|---|
|put(1, 10)|1|—|
|put(2, 20)|1 → 2|—|
|get(1)|2 → 1|10|
|put(3, 30)|1 → 3|Evict 2|
|get(2)|1 → 3|-1|
|get(3)|1 → 3|30|

|**Operation**|**Complexity**|
|---|---|
|get()|O(1) average|
|put()|O(1) average|

|**Operation**|**Complexity**|
|---|---|
|Remove known node|O(1)|
|Insert at end|O(1)|
|Total space|O(capacity)|

**Recognition rule: Constant-time lookup and dynamic order suggests a hash map + doubly linked list.**

## 7. How to identify the correct pattern

Recognize the structural requirement rather than memorize individual solutions.

#### 7.1 Pattern recognition by keywords

|**Requirement**|**Pattern**|
|---|---|
|Count, search, find value|Traversal|
|Delete, remove, insert|Dummy node|
|Reverse entire list|Three-pointer reversal|
|Reverse between positions|Sublist reversal|
|Reverse every k nodes|Group reversal|
|Middle, half, midpoint|Fast and slow|
|Cycle, loop|Floyd’s algorithm|
|Nth node from end|Fixed gap|
|Two sorted lists|Two-pointer merging|
|Multiple sorted lists|Heap or divide and conquer|
|Palindrome|Middle + reversal + comparison|
|Reorder, alternate|Split + reverse + merge|
|Partition around value|Multiple dummy lists|
|Shared nodes, intersection|Pointer switching|
|Deep copy, random references|Hash map / interweaving|
|Digits, addition, carry|Linked list arithmetic|
|Sort in O(n log n)|Merge sort|
|Cache, eviction, recency|Doubly linked list + hashing|

#### 7.2 Pattern selection guide

|**Task**|**Technique and action**|
|---|---|
|Insert or delete|Dummy: use a sentinel predecessor.|
|Reverse order|In-place reversal: save next before redirecting.|
|Reverse range|Sublist reversal: locate predecessor and reconnect boundaries.|
|Reverse groups|Group reversal: confirm k nodes before reversing.|
|Middle / cycle|Fast-slow: advance one and two steps.|
|Position from end|Fixed gap: separate then advance both.|
|Merge sorted lists|Two pointers for two; heap or pairwise for k.|
|Reorder / palindrome|Split, reverse second half, merge or compare.|
|Intersection|Switch heads to equalize distances.|
|Copy arbitrary references|Map originals to clones, then reconstruct.|
|Sort|Split, recursively sort, merge.|
|LRU cache|Dictionary lookup; list maintains order.|
|Arithmetic|Process digits with carry.|

#### 7.3 Pattern decision tree

![Figure 21](images/Linked_List_Technique_in_Python/figure-21.png)

**Figure 21.** Select a technique according to the primary structural operation required.

## 8. Pattern combinations

|**Problem**|**Patterns combined**|
|---|---|
|Remove Nth Node From End|Dummy + fixed gap|
|Reverse Linked List II|Dummy + local reversal|
|Reverse Nodes in k-Group|Dummy + group traversal + reversal|
|Reorder List|Fast/slow + reversal + alternating merge|
|Palindrome Linked List|Fast/slow + reversal + comparison|
|Sort List|Fast/slow + recursion + sorted merge|
|Partition List|Multiple dummy nodes + reconnection|
|Rotate List|Counting + circular connection + split|
|Copy List with Random Pointer|Traversal + hash mapping|
|LRU Cache|Hash map + doubly linked list|
|Merge k Sorted Lists|Heap + dummy node|

#### Additional example: Rotate List — 61

Rotate right by k positions. Input: 1 → 2 → 3 → 4 → 5, k = 2. Output: 4 → 5 → 1 → 2 → 3.

![Figure 22](images/Linked_List_Technique_in_Python/figure-22.png)

**Figure 22.** Rotation temporarily forms a cycle and breaks it at the new tail.

```python
def rotateRight(head, k):
    if not head or not head.next or k == 0:
        return head
    length = 1
    tail = head
    while tail.next:
        tail = tail.next
        length += 1
    k %= length
    if k == 0:
        return head
    tail.next = head
    new_tail = head
    for _ in range(length - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head
```

**Complexity:** O(n) time, O(1) auxiliary space. k %= length avoids complete rotations.

## 9. General problem-solving framework

**1**

##### Identify required operation

Traversal, deletion, reversal, merging, splitting, detection or design.

- **2**

##### Can the head change?

- Use a dummy node or explicitly track new head.

**3**

##### Select pointer strategy

- Single, previous/current/next, fast/slow, fixed gap or multiple lists.

**4**

##### Identify boundaries

Predecessor, first node, last node and successor of modified region.

**5**

##### Preserve references

Never overwrite the only reference to unprocessed nodes.

**6**

##### Reconnect and terminate

- Ensure final node points to None unless cycle is intentional.

##### Check invariants and edge cases

**7** Verify identity, order, reachability, termination, complexity.

_Seven steps for reasoning about linked list algorithms._

#### The pointer invariant principle

An invariant remains true before and after each iteration. It clarifies what each reference represents and supports correctness proofs.

|**Pattern**|**Loop invariant**|
|---|---|
|Traversal|All nodes before curr have been processed|
|Reversal|prev points to reversed processed portion|
|Dummy deletion|Nodes before and including curr are valid|

|**Pattern**|**Loop invariant**|
|---|---|
|Fixed gap|Fast remains k positions ahead of slow|
|Sorted merge|Constructed result remains sorted|
|Group reversal|All groups before group_prev are correctly processed|
|LRU cache|Recency list matches dictionary|

## 10. Common mistakes and pitfalls

#### 1. Losing the remaining linked list

```python
# Incorrect
curr.next = prev
curr = curr.next
```

```python
# Correct
nxt = curr.next
curr.next = prev
prev = curr
curr = nxt
```

Overwriting curr.next before saving it can lose the unprocessed portion.

#### 2. Forgetting the empty list

```python
# Incorrect: fast = head.next when head is None
if not head:
    return None
fast = head.next
```

#### 3. Incorrect fast-pointer condition

```python
# Incorrect: while fast.next:
while fast and fast.next:
    fast = fast.next.next
```

#### 4. Returning the old head after reversal

```python
# Incorrect: return head
return prev
```

The old head becomes the tail.

#### 5. Comparing values instead of identity

```python
# Incorrect: if slow.val == fast.val:
if slow is fast:
    return True
```

Different nodes may have equal values.

#### 6. Forgetting to terminate the final list

Partitioning or rearranging can leave stale references and unintended cycles. Set tail.next = None where an obsolete next reference remains.

#### 7. Advancing after deletion

```python
if curr.next.val == val:
    curr.next = curr.next.next
else:
    curr = curr.next
```

Check the new curr.next before advancing.

#### 8. Forgetting recursion stack

|**Implementation**|**Auxiliary space**|
|---|---|
|Iterative reversal|O(1)|
|Recursive reversal|O(n)|
|Recursive merge sort|O(log n)|

Python has a finite recursion depth, so iterative approaches are preferable for long linear traversals.

#### 9. Misunderstanding Python references

```python
a = head
b = a
b.val = 100     # Mutates the node seen through a
b = b.next      # Reassigns only b
```

![Figure 23](images/Linked_List_Technique_in_Python/figure-23.png)

**Figure 23.** Reassigning a variable differs from modifying a node’s next reference.

|**Statement**|**Effect**|
|---|---|
|curr = curr.next|Moves a local reference|
|curr.next = nxt|Changes list structure|
|curr.val = x|Changes stored data|
|node = ListNode(x)|Creates new node|
|a is b|Tests object identity|

## 11. Edge cases checklist

Select cases relevant to the algorithm and its input constraints.

|**Test cases 1–10**|**Test cases 11–20**|
|---|---|
|[ ] Empty linked list|[ ] k = 1|
|[ ] Single-node linked list|[ ] k equals list length|
|[ ] Two-node linked list|[ ] k exceeds list length, if allowed|
|[ ] Odd number of nodes|[ ] Cycle starts at head|
|[ ] Even number of nodes|[ ] Cycle contains a single node|
|[ ] Duplicate node values|[ ] No intersection|
|[ ] All nodes match removal condition|[ ] Intersection at head|
|[ ] No nodes match removal condition|[ ] Final carry remains after addition|
|[ ] Operation changes head|[ ] Incomplete final reversal group|
|[ ] Operation changes tail|[ ] Original list must remain unchanged|

_Printable testing checklist._

## 12. Master time and space complexity table

n and m are individual list lengths, N is total nodes across lists, and k is the number of lists for k-way merging.

|**Algorithm**|**Time**|**Auxiliary space**|
|---|---|---|
|Traversal|O(n)|O(1)|
|Insert at head|O(1)|O(1)|
|Delete by value|O(n)|O(1)|
|Dummy node removal|O(n)|O(1)|
|Iterative reversal|O(n)|O(1)|
|Recursive reversal|O(n)|O(n)|
|Find middle|O(n)|O(1)|
|Floyd cycle detection|O(n)|O(1)|
|Hash-set cycle detection|O(n) average|O(n)|
|Find cycle entrance|O(n)|O(1)|
|Remove nth from end|O(n)|O(1)|

|**Algorithm**|**Time**|**Auxiliary space**|
|---|---|---|
|Merge two sorted lists|O(m + n)|O(1)|
|Reorder list|O(n)|O(1)|
|Palindrome check|O(n)|O(1)|
|Partition list|O(n)|O(1)|
|Reverse sublist|O(n)|O(1)|
|Reverse k-group|O(n)|O(1)|
|Intersection|O(m + n)|O(1)|
|Copy random list — hashmap|O(n) average|O(n)|
|Copy random list — interweaving|O(n)|O(1)|
|Add two numbers|O(max(m, n))|O(1)|
|Rotate list|O(n)|O(1)|
|Top-down merge sort|O(n log n)|O(log n)|
|Bottom-up merge sort|O(n log n)|O(1)|
|Merge k lists — heap|O(k + N log k)|O(k)|
|LRU cache|O(1) average per op|O(capacity)|

Auxiliary space excludes required output nodes. Hash-table complexities assume average-case behavior.

![Figure 24](images/Linked_List_Technique_in_Python/figure-24.png)

**Figure 24.** Theoretical growth rates explain why linear traversal and merge sort are preferable to repeated quadratic scans. Not measured runtimes.

## 13. Python utilities for practicing linked lists

#### Convert Python list to linked list

```python
def build_list(values):
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next
```

#### Convert linked list to Python list

```python
def to_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result
```

Assumes acyclic input.

#### Print safely

```python
def print_list(head):
    seen = set()
    values = []
    while head:
        if head in seen:
            values.append(f"Cycle({head.val})")
            break
        seen.add(head)
        values.append(str(head.val))
        head = head.next
    else:
        values.append("None")
    print(" -> ".join(values))
```

#### Test your solution

```python
head = build_list([1, 2, 3, 4, 5])
head = reverseList(head)
print(to_list(head))
assert to_list(head) == [5, 4, 3, 2, 1]
# Output: [5, 4, 3, 2, 1]
```

## 14. Practice problems by difficulty

27 problems arranged by learning progression rather than strictly by official difficulty. Mark each completed problem in the tracker.

**Level 1 — Fundamentals**

|**Done / ID**|**Problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|[ ] 206|Reverse Linked List|Easy|Reversal|
|[ ] 876|Middle of the Linked List|Easy|Fast/slow|
|[ ] 203|Remove Linked List Elements|Easy|Dummy|
|[ ] 21|Merge Two Sorted Lists|Easy|Merging|
|[ ] 83|Remove Duplicates from Sorted List|Easy|Traversal|
|[ ] 141|Linked List Cycle|Easy|Fast/slow|
|[ ] 160|Intersection of Two Linked Lists|Easy|Switching|
|[ ] 234|Palindrome Linked List|Easy|Combined|

**Level 2 — Intermediate patterns**

|**Done / ID**|**Problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|[ ] 19|Remove Nth Node From End of List|Medium|Fixed gap|
|[ ] 2|Add Two Numbers|Medium|Arithmetic|
|[ ] 24|Swap Nodes in Pairs|Medium|Group reversal|
|[ ] 92|Reverse Linked List II|Medium|Sublist reversal|
|[ ] 142|Linked List Cycle II|Medium|Floyd|
|[ ] 86|Partition List|Medium|Split/reconnect|
|[ ] 61|Rotate List|Medium|Circular|
|[ ] 328|Odd Even Linked List|Medium|Split/reconnect|
|[ ] 82|Remove Duplicates from Sorted List II|Medium|Dummy|
|[ ] 143|Reorder List|Medium|Combined|

**Level 3 — Advanced patterns**

|**Done / ID**|**Problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|[ ] 138|Copy List with Random Pointer|Medium|Hash mapping|
|[ ] 148|Sort List|Medium|Merge sort|
|[ ] 146|LRU Cache|Medium|DLL + map|
|[ ] 445|Add Two Numbers II|Medium|Stack/reversal|
|[ ] 707|Design Linked List|Medium|Design|
|[ ] 2130|Maximum Twin Sum of a Linked List|Medium|Middle/reversal|
|[ ] 23|Merge k Sorted Lists|Hard|Heap/merge|
|[ ] 25|Reverse Nodes in k-Group|Hard|Group reversal|
|[ ] 460|LFU Cache|Hard|Hashing + DLL|

_Practice progress: ______ / 27 completed._

## 15. Seven-day study roadmap

|**Day**|**Topics**|**Practice problems**|
|---|---|---|
|1|Fundamentals, traversal, dummy|203, 83, 707|
|2|Reversal, local reversal, swapping|206, 92, 24|
|3|Fast/slow and fixed gap|876, 141, 142, 19|
|4|Splitting, merging, intersection|21, 160, 86, 328|
|5|Combined patterns, arithmetic|143, 234, 61, 2|
|6|Advanced reversal, sorting, cloning|25, 148, 138, 23|
|7|Cache design and revision|146, 460; revisit weak problems|

![Figure 25](images/Linked_List_Technique_in_Python/figure-25.png)

**Figure 25.** Suggested study-time allocation emphasizes independent problem solving.

Adjust the schedule to your pace. Spend extra time on reversal and pointer manipulation if unfamiliar.

## 16. Quick revision cheat sheet

Reproduce these essential templates without referring to notes.

#### 1. Traversal

```python
curr = head
while curr:
    curr = curr.next
```

#### 2. Dummy node

```python
dummy = ListNode(0, head)
curr = dummy
# Modify list
return dummy.next
```

#### 3. Reverse linked list

```python
prev, curr = None, head
while curr:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
return prev
```

#### 4. Fast and slow

```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

#### 5. Fixed gap

```python
slow = fast = head
for _ in range(k):
    fast = fast.next
while fast:
    slow = slow.next
    fast = fast.next
```

Assumes k is valid and positive.

#### 6. Merge sorted lists

```python
dummy = ListNode()
tail = dummy
while a and b:
    if a.val <= b.val:
        tail.next = a
        a = a.next
    else:
        tail.next = b
        b = b.next
    tail = tail.next
tail.next = a or b
return dummy.next
```

#### 7. Delete next node

```python
curr.next = curr.next.next
```

#### 8. Insert after known node

```python
node.next = curr.next
curr.next = node
```

#### 9. Pointer switching

```python
a, b = headA, headB
while a is not b:
    a = a.next if a else headB
    b = b.next if b else headA
return a
```

#### 10. Split list

```python
second = slow.next
slow.next = None
```

#### 11. Doubly linked list removal

```python
node.prev.next = node.next
node.next.prev = node.prev
```

#### 12. Doubly linked list insertion

```python
node.prev = prev
node.next = nxt
prev.next = node
nxt.prev = node
```

prev and nxt must be adjacent before insertion.

## 17. Knowledge assessment

Choose one answer per question. Check your answers using the answer key on the following section.

###### 1. Which pattern finds the middle in one traversal?

- [ ] A. Hash map

- [ ] B. Fast and slow pointers

- [ ] C. Fixed gap

- [ ] D. Merge sort

###### 2. What must you save before reversing curr.next?

- [ ] A. Head value

- [ ] B. Previous node value

- [ ] C. Original curr.next reference

[ ] D. List length

###### 3. Which technique simplifies deleting the first node?

- [ ] A. Dummy node

- [ ] B. Min-heap

- [ ] C. Recursion

- [ ] D. Hash set

###### 4. How do you find the nth node from the end in constant space?

- [ ] A. Sort the list

- [ ] B. Fixed gap between pointers

- [ ] C. Dictionary

- [ ] D. Binary search

###### 5. What should you compare to detect an intersection?

- [ ] A. Node values

- [ ] B. Lengths only

- [ ] C. Node identity

- [ ] D. Positions only

###### 6. Which patterns solve Reorder List efficiently?

- [ ] A. Heap and hashing

- [ ] B. Traversal only

- [ ] C. Binary search and recursion

- [ ] D. Find middle, reverse, alternate merge

###### 7. Which sorting technique is natural for linked lists?

- [ ] A. Merge sort

- [ ] B. Heap sort

- [ ] C. Counting sort for all inputs

- [ ] D. Bubble sort

###### 8. Auxiliary space of iterative reversal?

- [ ] A. O(n)

- [ ] B. O(log n)

- [ ] C. O(1)

- [ ] D. O(n²)

###### 9. Which structures support O(1) average-time LRU cache?

[ ] A. Array and stack

- [ ] B. Hash map and doubly linked list

- [ ] C. Queue and heap

- [ ] D. BST alone

###### 10. Why initialize prev = group_next during k-group reversal?

- [ ] A. Count nodes

- [ ] B. Find midpoint

- [ ] C. Detect cycle

- [ ] D. Connect reversed group tail to next group

#### Answer key

|**Question**|**Answer**|**Explanation**|
|---|---|---|
|1|B. Fast and slow pointers|Fast moves twice as quickly, so slow reaches the middle.|
|2|C. Original curr.next reference|Saving next prevents loss of unprocessed nodes.|
|3|A. Dummy node|A sentinel creates a predecessor for head.|
|4|B. Fixed gap between pointers|Advance one pointer n positions; move both until leading<br>pointer reaches None.|
|5|C. Node identity|Intersection means shared actual objects.|
|6|D. Find middle, reverse, alternate merge|Reversing the second half allows opposite ends to<br>interleave.|
|7|A. Merge sort|Merge sort redirects references, no random indexing<br>required.|
|8|C. O(1)|Only a constant number of references is required.|
|9|B. Hash map and doubly linked list|Map gives lookup; list maintains recency.|
|10|D. Connect reversed group tail to next<br>group|Old first node becomes tail and points to following<br>section.|

Score: ____ / 10. 9–10: strong understanding; practice independent implementation. 7–8: good foundation; review incorrect answers. Below 7: revisit fundamental patterns.

## 18. Final mental model

![Figure 26](images/Linked_List_Technique_in_Python/figure-26.png)

**Figure 26.** The core mental model connects problems to reusable reference-manipulation strategies.

#### The five patterns to master first

|**Priority**|**Pattern**|**Why**|
|---|---|---|
|1|In-place reversal|Foundation for advanced problems|
|2|Fast and slow|Middle, cycles, splitting|
|3|Dummy node|Simplifies structural changes|
|4|Fixed gap|Positions relative to end|
|5|Sorted merging|Foundation for merging and sorting|

Then progress to sublist reversal, group reversal, pointer switching, cloning, and data structure design. Implementations generally assume valid constraints and acyclic input unless cycle handling is explicit.

**The golden rule: Before changing a node’s reference, save every reference you will need afterward.**

Linked list problems are fundamentally about maintaining references, preserving connectivity, managing boundaries and recognizing reusable pointer patterns. Master these concepts rather than memorizing dozens of individual solutions.
