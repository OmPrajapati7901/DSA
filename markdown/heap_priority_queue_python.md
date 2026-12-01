# Heap (Priority Queue)

### Complete pattern-based guide in Python

A practical reference for learning binary heaps, recognizing common problem patterns, implementing reusable solutions, and revising for coding interviews.

![Figure 1](images/heap_priority_queue_python/figure-01.png)

**Figure 1.** A min heap exposes its smallest value at the root; a max heap exposes its largest value.

#### Contents

|**Sections**|**Topics**|
|---|---|
|1–4|Fundamentals, problem recognition, internal mechanics, Python heapq|
|5–6|Fourteen reusable patterns and worked examples|
|7–8|Implementation from scratch and custom priorities|
|9–13|Decision tree, comparisons, mistakes, templates, complexity|
|14–17|Practice roadmap, seven-day study plan, cheat sheet, mental model|

Step-by-step figures show every state of each demonstration. Heap arrays are displayed in priority order where noted, not necessarily their internal layout.

## 1. What is a Heap?

A **heap** is a specialized tree-based data structure that efficiently retrieves the smallest or largest element from a dynamically changing collection. Use it when you need the next most important element without sorting the entire collection each time.

**Structural property:** A binary heap is a complete binary tree. **Ordering property:** each parent satisfies the heap ordering condition relative to its children. A heap is not completely sorted; only parent-child ordering is guaranteed.

## 2. How to recognize Heap problems

|**Keywords / characteristics**|**Likely pattern**|
|---|---|
|K largest elements|Min heap of size K|
|K smallest elements|Max heap of size K|
|Kth largest or smallest|Fixed-size heap|
|Top K frequent elements|Hashing + heap|
|K closest points|Distance + heap|
|Merge K sorted lists|Min heap|
|Running median|Two heaps|
|Minimum cost to combine|Greedy + min heap|
|Minimum meeting rooms|Min heap|
|Task scheduling|Heap + greedy|
|Shortest weighted path|Dijkstra + min heap|
|Median of sliding window|Two heaps + lazy deletion|
|Repeatedly select best candidate|Priority queue|
|Dynamically changing priorities|Heap + lazy deletion|
|Kth smallest across sorted collections|Heap + frontier expansion|

![Figure 2](images/heap_priority_queue_python/figure-02.png)

**Figure 2.** Repeatedly select the highest-priority available candidate, process it, and update the collection.

**Core question:** Do I repeatedly need the smallest, largest, or highest-priority element while the collection changes? If yes, consider a heap.

## 3. Internal working of a Heap

A binary heap is conceptually a tree but is usually implemented using an array.

![Figure 3](images/heap_priority_queue_python/figure-03.png)

**Figure 3.** Level-order array representation of a binary min heap. Indices start at zero.

|**Relationship**|**Formula**|
|---|---|
|Parent (i > 0)|(i - 1) // 2|
|Left child|2 * i + 1|
|Right child|2 * i + 2|
|Root|0|

A complete binary tree with N elements has height O(log N), which explains logarithmic insertion and removal.

#### 3.1 Insertion — sift up

Append the value to the end of the array. Compare it with its parent, swap when the heap property is violated, and repeat until the ordering is restored.

![Figure 4](images/heap_priority_queue_python/figure-04.png)

**Figure 4.** Insertion of 1 into a min heap: append, then sift upward. Time: O(log N).

## 3.2 Removal — sift down

Remove the root, move the last element to the root, compare it with its children, and swap with the smaller child whenever needed. Continue until the heap property is restored.

![Figure 5](images/heap_priority_queue_python/figure-05.png)

**Figure 5.** Removing the minimum value 1: the replacement root 10 sifts down. Time: O(log N).

## 4. Heap operations in Python

Python provides the built-in **heapq** module.

#### 4.1 Min heap

```python
import heapq
heap = []
heapq.heappush(heap, 30)
heapq.heappush(heap, 10)
heapq.heappush(heap, 20)
heapq.heappush(heap, 5)
print(heap)                 # [5, 10, 20, 30]
print(heap[0])              # 5
print(heapq.heappop(heap))   # 5
print(heap[0])              # 10
```

#### 4.2 Convert an existing array into a heap

```python
import heapq
nums = [30, 10, 50, 5, 20]
heapq.heapify(nums)
print(nums)     # [5, 10, 50, 30, 20]
print(nums[0])  # 5
```

heapify() modifies the original list in place in O(N) time.

## 4.3 Max heap

A widely compatible way to implement a max heap is to negate numeric values.

```python
import heapq
heap = []
for num in [10, 30, 20, 5]:
    heapq.heappush(heap, -num)
print(-heap[0])             # 30
print(-heapq.heappop(heap))  # 30
print(-heapq.heappop(heap))  # 20
```

![Figure 6](images/heap_priority_queue_python/figure-06.png)

**Figure 6.** Negating priorities reverses the order; negating the root recovers the maximum original value.

Python 3.14 and later also provide native max-heap operations. The negative-value approach is useful for compatibility with older coding platforms.

```python
import heapq
heap = [10, 30, 20, 5]
heapq.heapify_max(heap)
heapq.heappush_max(heap, 50)
print(heapq.heappop_max(heap))  # 50
```

#### 4.4 Python heap operations cheat sheet

|**Operation**|**Time**|
|---|---|
|heapify(heap)|O(N)|
|heappush(heap, x)|O(log N)|
|heappop(heap)|O(log N)|
|heap[0]|O(1)|
|heappushpop(heap, x)|O(log N)|
|heapreplace(heap, x)|O(log N)|
|Search arbitrary element|O(N)|
|Remove arbitrary element and restore heap|O(N)|
|nlargest(k, nums) / nsmallest(k, nums)|O(N log K) typically|

Heap storage requires O(N) space for N elements.

## 4.5 heappushpop() vs heapreplace()

```python
heap = [3, 5, 7]
result = heapq.heappushpop(heap, 2)
print(result)  # 2
print(heap)    # [3, 5, 7]
heap = [3, 5, 7]
result = heapq.heapreplace(heap, 2)
print(result)  # 3
print(heap)    # [2, 5, 7]
```

|**Function**|**Behavior**|
|---|---|
|heappushpop()|Push first, then remove the smallest.|
|heapreplace()|Remove current root first, then insert.|

heapreplace() requires a nonempty heap.

## 5. Master list of Heap patterns

|**#**|**Pattern**|**Data structure**|**Difficulty**|
|---|---|---|---|
|1|Top K largest|Min heap|Easy|
|2|Top K smallest|Max heap|Easy|
|3|Kth largest / smallest|Fixed-size heap|Medium|
|4|Top K frequent|Hash map + heap|Medium|
|5|K closest|Heap + distance|Medium|
|6|K-way merge|Min heap|Medium|
|7|Running median|Min + max heap|Hard|
|8|Greedy merging|Min heap|Medium|
|9|Intervals / allocation|Min heap|Medium|
|10|Task scheduling|Heap + queue|Medium|
|11|Shortest path|Graph + min heap|Medium|
|12|Frontier expansion|Heap + visited set (if needed)|Medium–Hard|
|13|Lazy deletion|Heap + hash map|Hard|
|14|Sliding window median|Two heaps + lazy deletion|Hard|

## 6. Heap patterns in detail

#### Pattern 1: Top K Largest Elements

**Recognition:** Find the K largest elements, retain K best scores, or track the largest values in a stream.

**Intuition:** Use a min heap of size K. Its root is the smallest retained candidate, which is the one to discard when a better candidate arrives.

![Figure 7](images/heap_priority_queue_python/figure-07.png)

**Figure 7.** Input [3, 2, 1, 5, 6, 4], K = 3. Retained candidates are shown in sorted order for readability; final set is [4, 5, 6].

#### Reusable template

```python
import heapq
def top_k_largest(nums, k):
    if k <= 0:
        return []
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap
```

#### Optimized version

```python
def top_k_largest(nums, k):
    if k <= 0:
        return []
    heap = []
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heapreplace(heap, num)
    return heap
```

Example: top_k_largest([3, 2, 1, 5, 6, 4], 3) returns [4, 6, 5], the values 4, 5 and 6 in heap order. A heap is not guaranteed sorted; use sorted(heap, reverse=True) if needed.

**Complexity:** O(N log K) time for K ≥ 2; O(K) space. K = 1 takes O(N) time.

**Invariant:** the heap contains the largest K elements seen so far, or all elements if fewer than K have arrived. **Practice problems:** 215 — Kth Largest Element in an Array; 703 — Kth Largest Element in a Stream.

## Pattern 2: Top K Smallest Elements

**Recognition:** Find K smallest values, cheapest products, shortest distances, or lowest costs. **Intuition:** use a max heap of size K, so the largest retained value can be removed when a smaller candidate arrives.

![Figure 8](images/heap_priority_queue_python/figure-08.png)

**Figure 8.** A bounded min heap retains K largest; a bounded max heap retains K smallest. The root is the eviction candidate.

```python
import heapq
def top_k_smallest(nums, k):
    if k <= 0:
        return []
    heap = []
    for num in nums:
        heapq.heappush(heap, -num)
        if len(heap) > k:
            heapq.heappop(heap)
    return [-num for num in heap]
nums = [7, 10, 4, 3, 20, 15]
print(top_k_smallest(nums, 3))  # [7, 3, 4]
```

The three smallest elements are 3, 4 and 7.

**Complexity:** O(N log K) time and O(K) space (K ≥ 2).

#### Python shortcuts

```python
heapq.nlargest(3, nums)
heapq.nsmallest(3, nums)
```

These are convenient when you do not need to maintain a heap manually.

#### Pattern 3: Kth Largest / Kth Smallest Element

**Recognition:** Return a single element at a particular rank. A min heap containing the K largest elements has the Kth largest at its root; a max heap containing the K smallest has the Kth smallest at its root.

![Figure 9](images/heap_priority_queue_python/figure-09.png)

**Figure 9.** Array [3, 2, 1, 5, 6, 4], K = 3: the third largest value is 4.

## Pattern 3 — reusable templates

```python
import heapq
def find_kth_largest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
def find_kth_smallest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")
    heap = []
    for num in nums:
        heapq.heappush(heap, -num)
        if len(heap) > k:
            heapq.heappop(heap)
    return -heap[0]
```

**Complexity:** O(N log K) time and O(K) space for K ≥ 2.

#### Heap vs sorting vs Quickselect

|**Approach**|**Time**|**Suitable for**|
|---|---|---|
|Sorting|O(N log N)|Fully ordered results|
|Fixed-size heap|O(N log K)|Small K, streaming input|
|Randomized Quickselect|O(N) expected|One-time rank queries|
|Full heap + K pops|O(N + K log N)|Repeated extraction|

Ordinary randomized Quickselect has O(N²) worst-case time.

## Pattern 4: Top K Frequent Elements

**Recognition:** Find the most common numbers, words, events, or categories. **Intuition:** hash to count frequencies, then retain the K highest-frequency candidates in a heap.

![Figure 10](images/heap_priority_queue_python/figure-10.png)

**Figure 10.** Frequency distribution for [1, 1, 1, 2, 2, 3], K = 2. The retained elements are 1 and 2.

```python
import heapq
from collections import Counter
def top_k_frequent(nums, k):
    if k <= 0:
        return []
    counts = Counter(nums)
    heap = []
    for num, freq in counts.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for freq, num in heap]
```

#### Why tuples?

```python
(2, 10) < (3, 5)   # True
(2, 5) < (2, 10)   # True
```

Python compares tuples lexicographically. (frequency, element) prioritizes frequency, then the element. If the problem requires a specific tie-breaking order (e.g. alphabetical words), adjust the comparison.

|**Metric**|**Complexity**|
|---|---|
|Frequency counting|O(N)|
|Heap processing|O(U log K)|
|Total time|O(N + U log K)|
|Space|O(U + K)|

N is the number of elements and U is the number of unique elements. For K = 1 the heap work is O(U).

**Practice problems:** 347 — Top K Frequent Elements; 692 — Top K Frequent Words; 451 — Sort Characters By Frequency.

## Pattern 5: K Closest Elements

**Recognition:** Find K nearest points, closest numbers, or smallest calculated costs. **Intuition:** maintain a max heap of K candidates with the smallest distances. Squared Euclidean distance is d² = x² + y²; the square root is unnecessary because it preserves ordering.

![Figure 11](images/heap_priority_queue_python/figure-11.png)

**Figure 11.** K = 2: the highlighted candidate points (1, 1) and (-1, 1) lie closest to the origin. The origin itself is a reference, not an input candidate.

```python
import heapq
def k_closest(points, k):
    if k <= 0:
        return []
    heap = []
    for x, y in points:
        distance = x*x + y*y
        heapq.heappush(heap, (-distance, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for dist, x, y in heap]
points = [[1, 1], [3, 3], [-1, 1], [-2, -2]]
print(k_closest(points, 2))  # [[-1, 1], [1, 1]]
```

**Complexity:** O(N log K) time and O(K) space for K ≥ 2.

#### Generalized scoring pattern

```python
priority = calculate_score(item)
heapq.heappush(heap, (priority, item))
```

Choose the sign of the priority according to whether the smallest or largest score should be evicted. Use a counter if objects are not comparable.

**Practice problems:** 973 — K Closest Points to Origin; 658 — Find K Closest Elements. For sorted arrays, binary search and two pointers may be better for problem 658.

## Pattern 6: K-Way Merge

**Recognition:** Merge multiple sorted arrays, linked lists, or streams. Combining everything and sorting takes O(N log N). Instead, keep the smallest unprocessed element from each sorted collection in a min heap.

![Figure 12](images/heap_priority_queue_python/figure-12.png)

**Figure 12.** The heap starts with the first element of each sorted list. Each pop replenishes from the same list if possible.

```python
import heapq
def merge_k_sorted_arrays(arrays):
    heap = []
    result = []
    for row, arr in enumerate(arrays):
        if arr:
            heapq.heappush(heap, (arr[0], row, 0))
    while heap:
        value, row, col = heapq.heappop(heap)
        result.append(value)
        next_col = col + 1
        if next_col < len(arrays[row]):
            next_value = arrays[row][next_col]
            heapq.heappush(heap, (next_value, row, next_col))
    return result
arrays = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
print(merge_k_sorted_arrays(arrays))
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

#### Dry run

|**Pop**|**Push**|**Heap candidates**|**Output**|
|---|---|---|---|
|—|1, 2, 3|1, 2, 3|[]|
|1|4|2, 3, 4|[1]|
|2|5|3, 4, 5|[1, 2]|
|3|6|4, 5, 6|[1, 2, 3]|
|4|7|5, 6, 7|[1, 2, 3, 4]|
|5|8|6, 7, 8|[1, 2, 3, 4, 5]|
|6|9|7, 8, 9|[1, 2, 3, 4, 5, 6]|
|7|—|8, 9|[1, 2, 3, 4, 5, 6, 7]|
|8|—|9|[1, 2, 3, 4, 5, 6, 7, 8]|
|9|—|Empty|[1, 2, 3, 4, 5, 6, 7, 8, 9]|

Heap contents are displayed in sorted priority order.

**Complexity:** O(K + N log K) time for K ≥ 2, O(K) auxiliary space and O(N) output space, where N is total elements and K is collections.

#### Built-in alternative

```python
import heapq
result = list(heapq.merge(*arrays))
```

heapq.merge() lazily merges sorted iterables.

**Practice problems:** 23 — Merge k Sorted Lists; 378 — Kth Smallest Element in a Sorted Matrix; 632 — Smallest Range Covering Elements from K Lists.

## Pattern 7: Two Heaps — Running Median

**Recognition:** Find the median of dynamically arriving numbers without sorting each time. Divide numbers into a lower half (max heap) and upper half (min heap).

![Figure 13](images/heap_priority_queue_python/figure-13.png)

**Figure 13.** Only the largest lower value and smallest upper value are needed to compute the median.

**Invariants:** Every lower element is at most every upper element. The lower half has the same number of elements as the upper half or exactly one extra.

```python
import heapq
class MedianFinder:
    def __init__(self):
        self.lower = []  # Max heap
        self.upper = []  # Min heap
    def add_num(self, num):
        # Add to lower half
        heapq.heappush(self.lower, -num)
        # Restore ordering
        largest_lower = -heapq.heappop(self.lower)
        heapq.heappush(self.upper, largest_lower)
        # Balance sizes
        if len(self.upper) > len(self.lower):
            smallest_upper = heapq.heappop(self.upper)
            heapq.heappush(self.lower, -smallest_upper)
    def find_median(self):
        if not self.lower:
            raise ValueError("No elements")
        if len(self.lower) > len(self.upper):
            return -self.lower[0]
        return (-self.lower[0] + self.upper[0]) / 2
```

![Figure 14](images/heap_priority_queue_python/figure-14.png)

**Figure 14.** Incoming stream [5, 2, 10, 4, 8]. Each row shows both halves in sorted order and the current median; highlighted values are the roots.

**Complexity:** Insertion O(log N); median lookup O(1); storage O(N).

**Practice problems:** 295 — Find Median from Data Stream; 480 — Sliding Window Median; 502 — IPO (two priority-based collections with a different invariant).

## Pattern 8: Greedy Merging — Minimum Cost

**Recognition:** Repeatedly combine elements with cost equal to their sum; minimize total cost (connecting ropes, merging files, Huffman coding). **Intuition:** combine the two smallest available elements first.

![Figure 15](images/heap_priority_queue_python/figure-15.png)

**Figure 15.** Ropes [4, 3, 2, 6] yield merge costs 5, 9 and 15, for a minimum total of 29.

```python
import heapq
def minimum_cost(ropes):
    heap = ropes.copy()
    heapq.heapify(heap)
    total_cost = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)
    return total_cost
```

**Why greedy works:** Elements merged early can contribute to multiple subsequent costs. Keeping those values small is optimal; an exchange argument establishes this for standard nonnegative additive merging.

**Complexity:** O(N log N) time; O(N) space for a copied heap, or O(1) auxiliary space when modifying the original list.

**Practice problems:** 1167 — Minimum Cost to Connect Sticks; 1046 — Last Stone Weight (related max-heap extraction); Huffman Coding.

## Pattern 9: Intervals and Resource Allocation

**Recognition:** Determine how many resources (meeting rooms, machines, servers) are required for overlapping intervals. **Intuition:** maintain a min heap of active ending times. If the earliest end is at or before the new start, release the resource.

![Figure 16](images/heap_priority_queue_python/figure-16.png)

**Figure 16.** Intervals [[0, 30], [5, 10], [15, 20]] need two rooms; C reuses the room occupied by B.

```python
import heapq
def min_meeting_rooms(intervals):
    intervals = sorted(intervals)
    heap = []
    max_rooms = 0
    for start, end in intervals:
        # Release all finished meetings
        while heap and heap[0] <= start:
            heapq.heappop(heap)
        # Allocate a room
        heapq.heappush(heap, end)
        max_rooms = max(max_rooms, len(heap))
    return max_rooms
```

#### Dry run

|**Meeting**|**Released**|**Active ending times**|**Rooms**|
|---|---|---|---|
|[0, 30]|None|[30]|1|
|[5, 10]|None|[10, 30]|2|
|[15, 20]|10|[20, 30]|2|

Answer: 2 rooms. This assumes nonempty half-open meeting intervals.

**Complexity:** O(N log N) time including sorting; O(N) space for the sorted copy and heap.

**Practice problems:** 253 — Meeting Rooms II; 2402 — Meeting Rooms III; 1094 — Car Pooling; 1834 — Single-Threaded CPU.

## Pattern 10: Task Scheduling — Heap + Queue

**Recognition:** Tasks have priorities, frequencies, cooldowns, arrival times, or execution constraints. Select the best eligible task repeatedly. For tasks A, A, A, B, B, B and cooldown = 2, identical tasks must have two intervening intervals.

![Figure 17](images/heap_priority_queue_python/figure-17.png)

**Figure 17.** Optimal schedule: A, B, idle, A, B, idle, A, B. Total time is eight units.

**Intuition:** A max heap holds eligible tasks by remaining frequency. A queue holds tasks until their cooldown finishes.

![Figure 18](images/heap_priority_queue_python/figure-18.png)

**Figure 18.** Tasks cycle between the priority queue and cooldown queue until all executions finish.

```python
import heapq
from collections import Counter, deque
def least_interval(tasks, n):
    counts = Counter(tasks)
    heap = [-freq for freq in counts.values()]
    heapq.heapify(heap)
    waiting = deque()
    time = 0
    while heap or waiting:
        # Release all eligible tasks
        while waiting and waiting[0][0] <= time:
            ready_time, remaining = waiting.popleft()
            heapq.heappush(heap, remaining)
        # Jump over idle time
        if not heap:
            time = waiting[0][0]
            continue
        # Execute most frequent eligible task
        remaining = heapq.heappop(heap) + 1
        if remaining < 0:
            ready_time = time + n + 1
            waiting.append((ready_time, remaining))
        time += 1
    return time
```

The queue works because every task has the same cooldown, so next eligible times occur in increasing order. Different cooldowns may require another min heap.

**Complexity:** O(N log(U + 1)) time and O(U) space for N tasks and U task types. Jumping over idle time avoids simulating every interval.

**Practice problems:** 621 — Task Scheduler; 767 — Reorganize String; 1834 — Single-Threaded CPU; 1882 — Process Tasks Using Servers.

## Pattern 11: Dijkstra’s Shortest Path

**Recognition:** Find minimum distance, cost, delay or path weight in a graph with nonnegative edge weights. Use a min heap of (distance, node) to process the smallest known tentative distance first.

![Figure 19](images/heap_priority_queue_python/figure-19.png)

**Figure 19.** Dijkstra expands the cheapest known path first. The highlighted path A → C → B → D has weight 1 + 2 + 1 = 4.

```python
import heapq
def dijkstra(graph, source):
    distances = {node: float("inf") for node in graph}
    distances[source] = 0
    heap = [(0, source)]
    while heap:
        distance, node = heapq.heappop(heap)
        # Ignore outdated entries
        if distance > distances[node]:
            continue
        for neighbor, weight in graph[node]:
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))
    return distances
graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 5)],
    "D": [("B", 1), ("C", 5)]
}
print(dijkstra(graph, "A"))
# {'A': 0, 'B': 3, 'C': 1, 'D': 4}
```

Assumptions: comparable node labels, nonnegative weights, adjacency-list entry for every vertex.

#### Dry run

|**Selected node**|**Distance**|**Updated distances**|
|---|---|---|
|A|0|B = 4, C = 1|
|C|1|B = 3, D = 6|
|B|3|D = 4|
|B (outdated)|4|Skip|
|D|4|No improvement|
|D (outdated)|6|Skip|

**Complexity:** O(V + E log(E + 1)) time with lazy heap, conventionally O((V + E) log V) for simple graphs; O(V + E) auxiliary space.

#### When to use another graph algorithm

|**Graph characteristics**|**Technique**|
|---|---|
|Unweighted|BFS|
|Equal positive weights|BFS|
|Weights 0 or 1|0–1 BFS|
|Nonnegative weights|Dijkstra|
|Negative weights|Bellman–Ford|
|All-pairs, small graph|Floyd–Warshall|

**Practice problems:** 743 — Network Delay Time; 1631 — Path With Minimum Effort; 1514 — Path with Maximum Probability; 778 — Swim in Rising Water.

## Pattern 12: Frontier Expansion — K Smallest Pairs

**Recognition:** Many possible combinations exist but only K smallest, largest or cheapest are needed. Avoid generating every combination. Given sorted nums1 = [1, 7, 11], nums2 = [2, 4, 6], K = 3, find pairs with smallest sums.

![Figure 20](images/heap_priority_queue_python/figure-20.png)

**Figure 20.** Each row of the implicit sum matrix is sorted. Merge the rows without materializing the entire matrix.

**Intuition:** Initialize a min heap with the first pair from the first K rows. Whenever a pair is removed, insert the next pair in that row.

```python
import heapq
def k_smallest_pairs(nums1, nums2, k):
    if not nums1 or not nums2 or k <= 0:
        return []
    heap = []
    result = []
    for i in range(min(k, len(nums1))):
        heap.append((nums1[i] + nums2[0], i, 0))
    heapq.heapify(heap)
    while heap and len(result) < k:
        total, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):
            heapq.heappush(heap, (nums1[i] + nums2[j+1], i, j+1))
    return result
# Output: [[1, 2], [1, 4], [1, 6]]
```

**Complexity:** O(H + R log(H + 1)) time and O(H) auxiliary space, where H = min(K, len(nums1)) and R = min(K, len(nums1) × len(nums2)). Naive generation considers N × M pairs.

#### General frontier template

```python
heap = [(initial_cost, initial_state)]
visited = {initial_state}
while heap:
    cost, state = heapq.heappop(heap)
    if is_goal(state):
        return state
    for next_state in expand(state):
        if next_state not in visited:
            visited.add(next_state)
            heapq.heappush(heap, (get_priority(next_state), next_state))
```

Use this template when priorities are intrinsic to states and expansion guarantees candidates become available correctly. For path-dependent costs, relax distances as in Dijkstra; do not mark states permanently visited on insertion.

**Practice problems:** 373 — Find K Pairs with Smallest Sums; 378 — Kth Smallest Element in a Sorted Matrix; 1439 — Find the Kth Smallest Sum of a Matrix With Sorted Rows; 264 — Ugly Number II.

## Pattern 13: Lazy Deletion — Heap + Hash Map

**Recognition:** Arbitrary deletion, priority updates, or invalidated values. Python heaps do not efficiently remove arbitrary entries or update priorities. **Intuition:** mark old entries invalid and discard them only when they reach the root.

![Figure 21](images/heap_priority_queue_python/figure-21.png)

**Figure 21.** Task B changes priority from 2 to 5. The old entry remains physically present but a version map marks it stale.

```python
import heapq
from itertools import count
class PriorityQueue:
    def __init__(self):
        self.heap = []
        self.active = {}
        self.counter = count()
    def add_or_update(self, task, priority):
        version = next(self.counter)
        self.active[task] = version
        heapq.heappush(self.heap, (priority, version, task))
    def remove(self, task):
        self.active.pop(task, None)
    def pop(self):
        while self.heap:
            priority, version, task = heapq.heappop(self.heap)
            if self.active.get(task) != version:
                continue
            del self.active[task]
            return task, priority
        raise IndexError("Priority queue is empty")
pq = PriorityQueue()
pq.add_or_update("A", 3)
pq.add_or_update("B", 2)
pq.add_or_update("C", 4)
pq.add_or_update("B", 5)
print(pq.pop())  # ('A', 3)
print(pq.pop())  # ('C', 4)
print(pq.pop())  # ('B', 5)
```

|**Operation**|**Complexity (H = physical heap size)**|
|---|---|
|Add / update|O(log H)|
|Logical removal|O(1) expected|
|Pop one physical entry|O(log H)|
|Pop valid entry|May skip several stale entries|
|Space|O(H)|

Each stale entry is discarded at most once, supporting amortized analysis. Physical heap size can be much larger than the active collection; periodically rebuilding controls memory.

**Practice problems:** 2353 — Design a Food Rating System; 2034 — Stock Price Fluctuation; 2349 — Design a Number Container System.

## Pattern 14: Sliding Window Median

**Recognition:** Compute the median of every contiguous subarray of size K. Combine sliding window, two heaps, and lazy deletion. Every window shift adds a new element and removes an old one.

![Figure 22](images/heap_priority_queue_python/figure-22.png)

**Figure 22.** For nums = [1, 3, -1, -3, 5, 3, 6, 7] and K = 3, all six windows yield medians [1, -1, -1, 3, 5, 6].

**Invariants:** Maintain logical counts separately from physical heap sizes, balance lower and upper halves, and prune stale roots before using them.

#### Python implementation

```python
import heapq
from collections import Counter
class DualHeap:
    def __init__(self):
        self.small = []  # Max heap
        self.large = []  # Min heap
        self.delayed = Counter()
        self.small_size = 0
        self.large_size = 0
    def prune(self, heap):
        sign = -1 if heap is self.small else 1
        while heap:
            num = sign * heap[0]
            if self.delayed[num] == 0:
                break
            heapq.heappop(heap)
            self.delayed[num] -= 1
            if self.delayed[num] == 0:
                del self.delayed[num]
    def balance(self):
        if self.small_size > self.large_size + 1:
            num = -heapq.heappop(self.small)
            heapq.heappush(self.large, num)
            self.small_size -= 1
            self.large_size += 1
            self.prune(self.small)
        elif self.small_size < self.large_size:
            num = heapq.heappop(self.large)
            heapq.heappush(self.small, -num)
            self.large_size -= 1
            self.small_size += 1
            self.prune(self.large)
    def add(self, num):
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
            self.small_size += 1
        else:
            heapq.heappush(self.large, num)
            self.large_size += 1
        self.balance()
    def remove(self, num):
        self.delayed[num] += 1
        if num <= -self.small[0]:
            self.small_size -= 1
            if num == -self.small[0]:
                self.prune(self.small)
        else:
            self.large_size -= 1
            if self.large and num == self.large[0]:
                self.prune(self.large)
        self.balance()
    def median(self):
        if self.small_size + self.large_size == 0:
            raise ValueError("No elements")
        if self.small_size > self.large_size:
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```

#### Sliding window driver

```python
def median_sliding_window(nums, k):
    if not 1 <= k <= len(nums):
        return []
    dual_heap = DualHeap()
    result = []
    for i, num in enumerate(nums):
        dual_heap.add(num)
        if i >= k:
            dual_heap.remove(nums[i-k])
        if i >= k - 1:
            result.append(dual_heap.median())
    return result
# Output: [1, -1, -1, 3, 5, 6]
```

|**Metric**|**Worst-case bound**|
|---|---|
|Total time|O(N log N)|
|Auxiliary space|O(N)|
|Median lookup|O(1)|

The logical window has K elements, but stale physical entries can accumulate. Efficient arbitrary removal or careful periodic rebuilding can achieve O(N log(K + 1)) time and O(K) auxiliary space. Lazy deletion alone does not guarantee bounded physical heaps.

**Practice problems:** 480 — Sliding Window Median; 295 — Find Median from Data Stream.

## 7. Heap implementation from scratch

Use heapq in most interviews. Implementing a heap from scratch helps explain the mechanics.

#### Custom Min Heap

```python
class MinHeap:
    def __init__(self):
        self.heap = []
    def peek(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]
    def push(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)
    def pop(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        value = self.heap.pop()
        if self.heap:
            self._sift_down(0)
        return value
    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[parent] <= self.heap[i]:
                break
            self.heap[parent], self.heap[i] = (
                self.heap[i], self.heap[parent]
            )
            i = parent
    def _sift_down(self, i):
        n = len(self.heap)
        while True:
            smallest = i
            left = 2 * i + 1
            right = 2 * i + 2
            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest == i:
                break
            self.heap[i], self.heap[smallest] = (
                self.heap[smallest], self.heap[i]
            )
            i = smallest
    def build(self, nums):
        self.heap = list(nums)
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self._sift_down(i)
```

#### Usage

```python
heap = MinHeap()
heap.push(10)
heap.push(5)
heap.push(20)
heap.push(1)
print(heap.peek())  # 1
print(heap.pop())   # 1
print(heap.pop())   # 5
```

#### Why heapify takes O(N), not O(N log N)

Although a single sift-down can take O(log N), most nodes are near the bottom and require little work.

![Figure 23](images/heap_priority_queue_python/figure-23.png)

**Figure 23.** A complete 15-node binary tree with the maximum number of levels each node can sift downward.

|**Nodes**|**Maximum work per node**|**Total**|
|---|---|---|
|8|0|0|
|4|1|4|
|2|2|4|
|1|3|3|
|15|—|11|

The total work is bounded by T(N) ≤ N × Σ(h / 2ʰ), for h = 0 to infinity. Since the series converges to a constant, **T(N) = O(N)** . Bottom-up heapification is more efficient than inserting N values individually, which costs O(N log N) in the worst case.

## 8. Priority queues with custom objects

A heap is a data structure; a priority queue is an abstract data type that processes items according to priority. A binary heap is one common implementation.

#### Tasks with priorities

```python
import heapq
tasks = []
heapq.heappush(tasks, (3, "Write report"))
heapq.heappush(tasks, (1, "Fix bug"))
heapq.heappush(tasks, (2, "Review code"))
while tasks:
    priority, task = heapq.heappop(tasks)
    print(task)
# Fix bug
# Review code
# Write report
```

#### Handling equal priorities

When equal priorities occur and objects do not support ordering, Python may raise TypeError.

```python
heapq.heappush(heap, (1, object_a))
heapq.heappush(heap, (1, object_b))
```

#### Solution: add a unique counter

```python
import heapq
from itertools import count
counter = count()
heap = []
heapq.heappush(heap, (1, next(counter), object_a))
heapq.heappush(heap, (1, next(counter), object_b))
# General structure: (priority, unique_counter, object)
```

The counter avoids comparing objects directly and preserves insertion order among equal priorities. Useful for linked-list nodes, tree nodes, custom classes, graph states and scheduling tasks.

## 9. Heap pattern selection decision tree

Identify the operation that needs to be optimized, then choose the heap structure and supporting technique.

![Figure 24](images/heap_priority_queue_python/figure-24.png)

**Figure 24.** Decision tree for selecting a reusable heap pattern.

## 10. Heap vs other data structures

|**Data structure**|**Best use case**|
|---|---|
|Array|Random access and traversal|
|Sorted array|Binary search and ordered queries|
|Stack|Last-in, first-out processing|
|Queue|First-in, first-out processing|
|Monotonic stack|Next greater / smaller element|
|Monotonic deque|Sliding window minimum / maximum|
|Hash map|Fast key lookup and frequency counting|
|Heap|Repeated minimum / maximum retrieval|
|Balanced BST|Ordered search, insertion and deletion|

#### Heap vs sorted array

|**Operation**|**Binary heap**|**Sorted array**|
|---|---|---|
|Find minimum|O(1) *|O(1)|
|Insert|O(log N)|O(N)|
|Remove minimum|O(log N) *|O(N) **|
|Search arbitrary value|O(N)|O(log N)|
|Access Kth smallest|Not direct|O(1)|

* Assuming a min heap. ** Assuming ascending array with shifting on removal of the first element.

#### Heap vs sorting for Top K

![Figure 25](images/heap_priority_queue_python/figure-25.png)

**Figure 25.** Illustrative asymptotic work estimates for N = 1,000,000 and K = 10, in millions of units; not measured runtimes. Constant factors, input, memory and streaming constraints matter.

Avoid a heap when you need fully sorted output, frequent arbitrary searches, direct rank queries or efficient arbitrary deletions. For sliding window maximum/minimum, a monotonic deque often achieves O(N) time.

## 11. Common mistakes

|**Mistake**|**Correct approach**|
|---|---|
|Assuming default heap is a max heap|heapq defaults to a min heap.|
|Using max heap for fixed-size Top K largest|Use a min heap.|
|Using min heap for fixed-size Top K smallest|Use a max heap.|
|Assuming the entire heap is sorted|Only the root is guaranteed extreme.|
|Forgetting max-heap negation|Return -heap[0] or -heappop(heap).|
|Pushing all elements for a small Top K|Maintain a heap of size K.|
|Popping an empty heap|Check whether heap is empty.|
|Unnecessary repeated pushes to build heap|Use heapify().|
|Forgetting tuple tie-breaking|Use secondary priority or unique counter.|
|Using physical sizes with lazy deletion|Maintain valid-element counts.|
|Not skipping outdated Dijkstra entries|Compare popped distance with current best.|
|Dijkstra with negative weights|Choose an appropriate alternative.|
|Assuming lazy deletion guarantees O(K) storage|Account for stale entries or rebuild periodically.|

#### Most important distinction

|**Objective**|**Heap type**|
|---|---|
|Repeatedly extract smallest|Min heap|
|Repeatedly extract largest|Max heap|
|Retain K largest|Min heap|
|Retain K smallest|Max heap|

For a bounded heap, the root is the **worst retained candidate** , not necessarily the best candidate.

## 12. Master Heap templates — Quick revision

#### Template A: Fixed-size heap

Use for Top K, Kth rank, frequency or distance ranking. Negate priorities to retain K smallest original values.

```python
import heapq
heap = []
for item in items:
    heapq.heappush(heap, item)
    if len(heap) > k:
        heapq.heappop(heap)
```

#### Template B: Process in priority order

Use for greedy algorithms and scheduling.

```python
heapq.heapify(heap)
while heap:
    best = heapq.heappop(heap)
    for candidate in generate_candidates(best):
        heapq.heappush(heap, candidate)
```

#### Template C: K-way merge

```python
heap = []
for i, arr in enumerate(arrays):
    if arr:
        heapq.heappush(heap, (arr[0], i, 0))
while heap:
    value, row, col = heapq.heappop(heap)
    process(value)
    if col + 1 < len(arrays[row]):
        heapq.heappush(heap, (arrays[row][col+1], row, col+1))
```

#### Template D: Two heaps

```python
lower = []
upper = []
def add(num):
    heapq.heappush(lower, -num)
    heapq.heappush(upper, -heapq.heappop(lower))
    if len(upper) > len(lower):
        heapq.heappush(lower, -heapq.heappop(upper))
```

#### Template E: Lazy deletion

```python
while heap and is_outdated(heap[0]):
    heapq.heappop(heap)
if heap:
    best = heapq.heappop(heap)
```

#### Template F: Resource allocation

```python
heap = []
answer = 0
for start, end in sorted(intervals):
    while heap and heap[0] <= start:
        heapq.heappop(heap)
    heapq.heappush(heap, end)
    answer = max(answer, len(heap))
```

These six templates cover the central mechanics behind most heap problems. Advanced problems often combine several. Templates use illustrative placeholders such as process() and generate_candidates().

## 13. Master time and space complexity table

|**Pattern**|**Time**|**Auxiliary space**|
|---|---|---|
|Build heap|O(N)|O(1) in place|
|Heap insertion|O(log N)|O(1) *|
|Heap removal|O(log N)|O(1)|
|Top K largest|O(N log K)|O(K)|
|Top K smallest|O(N log K)|O(K)|
|Kth largest / smallest|O(N log K)|O(K)|
|Top K frequent|O(N + U log K)|O(U + K)|
|K closest points|O(N log K)|O(K)|
|K-way merge|O(K + N log K)|O(K)|
|Running median|O(log N) per insertion|O(N)|
|Greedy merging|O(N log N)|O(N) **|
|Meeting rooms|O(N log N)|O(N)|
|Task scheduler|O(N log(U + 1))|O(U)|
|Dijkstra|O(V + E log(E + 1))|O(V + E)|
|Frontier: K smallest pairs|O(H + R log(H + 1))|O(H)|
|Lazy deletion|O(log H) per physical pop|O(H)|
|Sliding window median|O(N log N) ***|O(N) ***|

N = number of elements; K = rank, window size or collection count; U = unique values; V = vertices; E = edges; H = physical heap size (or frontier size for K smallest pairs); R = number of returned pairs.

O(N log K) assumes K ≥ 2; for K = 1 fixed-size algorithms take O(N). * Excluding occasional dynamic array resizing. ** Using a copied heap. *** For the presented lazy-deletion implementation.

## 14. Heap practice roadmap

Problems are arranged by learning progression rather than by number. Check off each problem as you complete it.

![Figure 26](images/heap_priority_queue_python/figure-26.png)

**Figure 26.** Printable progress tracker, initially zero of 29 problems.

#### Level 1 — Fundamentals (0/4)

|**Done**|**Problem**|**Technique**|
|---|---|---|
|☐|1046. Last Stone Weight|Max heap|
|☐|703. Kth Largest Element in a Stream|Fixed-size heap|
|☐|215. Kth Largest Element in an Array|Top K|
|☐|506. Relative Ranks|Priority ordering|

#### Level 2 — Top K and ranking (0/5)

|**Done**|**Problem**|**Technique**|
|---|---|---|
|☐|347. Top K Frequent Elements|Hashing + heap|
|☐|973. K Closest Points to Origin|Distance + heap|
|☐|692. Top K Frequent Words|Custom ordering|
|☐|658. Find K Closest Elements|Top K|
|☐|1337. The K Weakest Rows in a Matrix|Ranking|

#### Level 3 — Merge and greedy (0/5)

|**Done**|**Problem**|**Technique**|
|---|---|---|
|☐|23. Merge k Sorted Lists|K-way merge|
|☐|378. Kth Smallest Element in a Sorted Matrix|Frontier|
|☐|373. Find K Pairs with Smallest Sums|Frontier|
|☐|1167. Minimum Cost to Connect Sticks|Greedy merging|
|☐|1642. Furthest Building You Can Reach|Greedy + heap|

#### Level 4 — Scheduling and intervals (0/6)

|**Done**|**Problem**|**Technique**|
|---|---|---|
|☐|253. Meeting Rooms II|Resource allocation|
|☐|621. Task Scheduler|Cooldown|
|☐|767. Reorganize String|Frequency scheduling|
|☐|1834. Single-Threaded CPU|Event scheduling|
|☐|1882. Process Tasks Using Servers|Two priority queues|
|☐|2402. Meeting Rooms III|Resource allocation|

#### Level 5 — Graphs and advanced heaps (0/9)

|**Done**|**Problem**|**Technique**|
|---|---|---|
|☐|295. Find Median from Data Stream|Two heaps|
|☐|743. Network Delay Time|Dijkstra|
|☐|1631. Path With Minimum Effort|Modified Dijkstra|
|☐|778. Swim in Rising Water|Priority traversal|
|☐|502. IPO|Two priority collections|
|☐|632. Smallest Range Covering Elements from K Lists|K-way merge|
|☐|2034. Stock Price Fluctuation|Lazy deletion|
|☐|2353. Design a Food Rating System|Custom priority|
|☐|480. Sliding Window Median|Two heaps + lazy deletion|

Many problems have multiple valid solutions. The roadmap groups each by its heap-based solution to train pattern recognition.

## 15. Seven-day Heap study plan

|**Day**|**Topics**|**Problems**|
|---|---|---|
|1|Heap fundamentals, heapq, sift up/down|1046, 703, 215|
|2|Top K, frequency, distance|347, 973, 692|
|3|K-way merge, frontier expansion|23, 373, 378|
|4|Greedy merging, intervals|1167, 1642, 253|
|5|Scheduling, cooldown, resource allocation|621, 767, 1834|
|6|Two heaps, shortest paths|295, 743, 1631|
|7|Lazy deletion, advanced patterns, revision|2034, 2353, 480|

#### Recommended study method

Identify the brute-force solution first. Determine which repeated operation causes inefficiency; choose the heap type; define its invariant; dry-run the algorithm; implement and analyze time and space complexity. Memorize the invariant and reusable template, not the entire solution.

## 16. Final revision cheat sheet

![Figure 27](images/heap_priority_queue_python/figure-27.png)

**Figure 27.** The four essential heap complexity facts.

|**Objective**|**Structure**|
|---|---|
|Top K largest|Min heap|
|Top K smallest|Max heap|
|Kth largest|Min heap root|
|Kth smallest|Max heap root|
|Merge K lists|Min heap|
|Running median|Two heaps|
|Minimum merging cost|Min heap + greedy|

|**Objective**|**Structure**|
|---|---|
|Task scheduling|Heap + queue|
|Meeting rooms|Min heap + intervals|
|Shortest weighted path|Dijkstra + min heap|
|Update / delete priorities|Heap + hash map|
|Sliding window median|Two heaps + lazy deletion|

#### Core Python operations

```python
heapq.heapify(heap)
heapq.heappush(heap, x)
heapq.heappop(heap)
heap[0]
```

## 17. Final mental model

Whenever you encounter a heap problem, ask:

**1.** What determines the priority of each element?

**2.** Do I need the smallest or largest priority?

**3.** Should I retain every candidate or only K candidates?

**4.** When should elements be inserted, removed, or replaced?

**5.** What invariant must the heap maintain?

The examples use negative values to implement max heaps for broad Python compatibility. Difficulty progression is organized for pattern learning.

###### A heap avoids repeatedly sorting an entire collection by efficiently maintaining access to its

**most important element.** Once you understand fixed-size heaps, K-way merging, two heaps, greedy selection and lazy deletion, advanced heap problems become combinations of familiar patterns.
