# Graphs in Python Complete pattern-based guide

**Data Structures & Algorithms · Study and revision report**

Graphs model relationships, connectivity, dependencies, routes, networks and state transitions. Mastering graphs means recognizing the appropriate pattern rather than memorizing isolated solutions. This report covers fundamentals, 20 reusable patterns, Python templates, complexity, practice problems and a revision plan.

**17 sections · 20 patterns · 32 numbered figures** Includes printable traversal sequences and practice checklists.

### Contents

1. Graph fundamentals

2. Graph representation in Python

3. Graph pattern roadmap

4. Core graph patterns (1–9)

5. Shortest-path graph patterns (10–13)

6. Advanced graph patterns (14–20)

7. Recognizing graph patterns

8. Problem-solving framework

9. Visited state

10. Complexity cheat sheet

11. Common mistakes

12. Python graph toolkit

13. Practice roadmap

14. 14-day study plan

15. Final revision cheat sheet

16. Mastery checklist

17. Final mental model

## 1. Graph fundamentals

### 1.1 What is a graph?

A graph consists of **vertices (nodes)** , the objects or entities, and **edges** , the connections between them. Mathematically, G = (V, E), where V is the set of vertices and E is the set of edges.

![Figure 1](images/Graphs_in_Python_Complete_Guide/figure-01.png)

**Figure 1.** A graph containing six vertices and seven undirected edges.

|**Application**|**Vertices**|**Edges**|
|---|---|---|
|Social networks|People|Friendships|
|Google Maps|Locations|Roads|
|Computer networks|Computers|Connections|
|Course scheduling|Courses|Prerequisites|
|Recommendation systems|Users and products|Interactions|
|Word transformation|Words|Valid transformations|
|Matrix problems|Cells|Valid movements|

### 1.2 Types of graphs

Undirected edges work in both directions; directed edges have a direction. Weighted edges have costs. A disconnected graph has separate groups that cannot reach one another. A cyclic graph has a cycle; an acyclic graph does not.

![Figure 2](images/Graphs_in_Python_Complete_Guide/figure-02.png)

**Figure 2.** Six common classifications. A graph can belong to multiple categories.

### 1.3 Important terminology

|**Term**|**Meaning**|
|---|---|
|Vertex|Individual node|
|Edge|Connection between nodes|
|Neighbor|Directly connected node|
|Degree|Number of incident edges in an undirected graph|
|Indegree|Number of incoming edges|
|Outdegree|Number of outgoing edges|
|Path|Sequence of connected vertices|
|Cycle|Closed path forming a loop|

|**Term**|**Meaning**|
|---|---|
|Connected component|Maximal connected group in an undirected graph|
|DAG|Directed Acyclic Graph|
|Sparse / dense graph|Relatively few / many edges|
|Self-loop|Edge connecting a vertex to itself|

#### Graph vs. tree

|**Property**|**Graph**|**Tree**|
|---|---|---|
|Cycles|May exist|No|
|Connectivity|May be disconnected|Connected|
|Edges|Variable|V − 1|
|Path between nodes|Possibly multiple|Exactly one simple path|
|Visited tracking|Usually required|Parent tracking often sufficient|

A tree is a special type of undirected graph.

## 2. Graph representation in Python

Consider the undirected graph below.

![Figure 3](images/Graphs_in_Python_Complete_Guide/figure-03.png)

**Figure 3.** Example graph used to compare representation methods.

### 2.1 Edge list

Store each edge as a pair of vertices. Best suited for Kruskal and Bellman-Ford. Space: O(E).

```python
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
```

### 2.2 Adjacency list — most commonly used

Store each vertex and its neighbors.

```python
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2, 4],
    4: [3]
}
```

![Figure 4](images/Graphs_in_Python_Complete_Guide/figure-04.png)

**Figure 4.** Each vertex maintains a list of immediate neighbors.

#### Building an adjacency list

```python
def build_graph(n, edges, directed=False):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
    return graph
```

For non-integer node labels:

```python
from collections import defaultdict
graph = defaultdict(list)
for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)
```

Space: O(V + E). Initialize isolated labeled vertices separately if needed.

### 2.3 Adjacency matrix

A two-dimensional matrix where <mark>`matrix[u][v] = 1`</mark> indicates an edge between u and v.

![Figure 5](images/Graphs_in_Python_Complete_Guide/figure-05.png)

**Figure 5.** The matrix is symmetric for an undirected graph. Green cells represent edges.

```python
def build_matrix(n, edges):
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1
    return matrix
```

### 2.4 Representation comparison

|**Operation**|**Edge list**|**Adjacency list**|**Adjacency matrix**|
|---|---|---|---|
|Space|O(E)|O(V + E)|O(V²)|
|Check edge|O(E)|O(degree)|O(1)|
|Find neighbors|O(E)|O(degree)|O(V)|
|Iterate all edges|O(E)|O(V + E)|O(V²)|
|Best use|Edge algorithms|General traversal|Dense graphs|

**Default:** Use an adjacency list unless the problem specifically requires another representation.

## 3. Graph pattern roadmap

|**No.**|**Pattern**|**Primary purpose**|
|---|---|---|
|1|Depth-First Search (DFS)|Exploration and reachability|
|2|Breadth-First Search (BFS)|Level-order exploration|
|3|Connected Components|Count independent groups|
|4|Grid Graph / Flood Fill|Matrix traversal|
|5|Multi-Source BFS|Simultaneous propagation|
|6|Cycle Detection|Circular relationships|
|7|Topological Sort|Dependency ordering|

|**No.**|**Pattern**|**Primary purpose**|
|---|---|---|
|8|Bipartite Graph|Two-group partitioning|
|9|Union-Find (DSU)|Dynamic connectivity|
|10|Dijkstra|Nonnegative weighted shortest path|
|11|0-1 BFS|Binary edge weights|
|12|Bellman-Ford|Negative-weight shortest path|
|13|Floyd-Warshall|All-pairs shortest paths|
|14|Minimum Spanning Tree|Minimum-cost connectivity|
|15|Implicit / State-Space Graph|Transformations and states|
|16|Graph Backtracking|Enumerate paths|
|17|DAG Dynamic Programming|Path optimization and counting|
|18|Strongly Connected Components|Mutual directed reachability|
|19|Bridges and Articulation Points|Critical connections|
|20|Eulerian Path|Traverse every edge exactly once|

Focus on patterns 1–10 first, then learn the advanced patterns.

## 4. Core graph patterns

### Pattern 1: Depth-First Search (DFS)

**Difficulty:** Beginner · **Priority:** Very high

#### Core intuition

Explore one branch as deeply as possible before returning and exploring another branch. DFS uses a stack, explicitly or through recursion.

![Figure 6](images/Graphs_in_Python_Complete_Guide/figure-06.png)

**Figure 6.**

#### Recognition signals

Path existence, visiting reachable nodes, connected regions, cycles, recursive exploration, and enumerating paths with backtracking.

#### Template A: Recursive DFS

```python
def dfs(graph, start):
    visited = set()
    order = []
    def explore(node):
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                explore(neighbor)
    explore(start)
    return order
```

#### Template B: Iterative DFS

```python
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order
```

#### Example

```python
graph = [[1, 2], [0, 3], [0, 3], [1, 2, 4], [3]]
print(dfs(graph, 0))  # [0, 1, 3, 2, 4]
```

**Complexity:** O(V + E) time, O(V) recursive auxiliary space, O(V + E) iterative auxiliary space for the template above. Marking on push can bound the stack to O(V), but may change the traversal order.

**Common mistakes:** Forgetting visited tracking in cyclic graphs; ignoring Python's recursion limit on deep graphs.

#### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|1971|Find if Path Exists in Graph|Easy|
|841|Keys and Rooms|Medium|
|133|Clone Graph|Medium|
|1466|Reorder Routes to Make All Paths Lead to the City Zero|Medium|

### Pattern 2: Breadth-First Search (BFS)

**Difficulty:** Beginner · **Priority:** Very high

#### Core intuition

Explore a graph level by level. BFS uses a FIFO queue and visits closest nodes before farther nodes.

![Figure 7](images/Graphs_in_Python_Complete_Guide/figure-07.png)

**Figure 7.** BFS discovers vertices by increasing unweighted distance.

**Recognition signals:** Minimum steps, unweighted shortest path, nearest destination, level-by-level traversal, minimum transformations.

#### Template A: Standard BFS

```python
from collections import deque
def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
```

#### Template B: Shortest path with distance

```python
from collections import deque
def shortest_path(graph, start, target):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, distance = queue.popleft()
        if node == target:
            return distance
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return -1
```

#### Dry run

|**Step**|**Node processed**|**Queue afterward**|
|---|---|---|
|Initial|—|[0]|
|1|0|[1, 2]|
|2|1|[2, 3]|
|3|2|[3]|
|4|3|[4]|
|5|4|[]|

Traversal: [0, 1, 2, 3, 4]. Shortest distance from 0 to 4: 3.

**Complexity:** O(V + E) time, O(V) auxiliary space. **Common mistake:** mark vertices visited when enqueuing, not dequeuing, to prevent repeated enqueues.

#### Practice problems

|**LeetCode**|**Problem**|**Difficulty**|
|---|---|---|
|1091|Shortest Path in Binary Matrix|Medium|
|752|Open the Lock|Medium|
|127|Word Ladder|Hard|
|1345|Jump Game IV|Hard|

#### DFS vs. BFS

|**Feature**|**DFS**|**BFS**|
|---|---|---|
|Data structure|Stack|Queue|
|Exploration|Depth first|Level first|
|Unweighted shortest path|Not guaranteed|Guaranteed|
|Reachability|Yes|Yes|
|Connected components|Yes|Yes|
|Backtracking|Natural|Less natural|
|Time|O(V + E)|O(V + E)|

**Mental rule:** DFS for exploration; BFS for the minimum number of equal-cost steps.

### Pattern 3: Connected Components

**Difficulty:** Beginner · **Priority:** Very high

#### Core intuition

One traversal only reaches nodes connected to the source. Iterate over every node and start a new traversal from each unvisited node.

![Figure 8](images/Graphs_in_Python_Complete_Guide/figure-08.png)

**Figure 8.** Three connected components, including an isolated vertex.

**Recognition signals:** Count groups, provinces, clusters, networks, disconnected regions, or check full connectivity.

```python
def count_components(n, edges):
    graph = build_graph(n, edges)
    visited = set()
    components = 0
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    for node in range(n):
        if node not in visited:
            components += 1
            dfs(node)
    return components
```

```python
n = 6
edges = [(0, 1), (1, 2), (2, 0), (3, 4)]
print(count_components(n, edges))  # 3
```

Vertex 5 is isolated but still counts as a component. O(V + E) time and total space.

**Practice:** 547 Number of Provinces; 323 Number of Connected Components in an Undirected Graph; 1319 Number of Operations to Make Network Connected; 2316 Count Unreachable Pairs of Nodes in an Undirected Graph.

### Pattern 4: Grid Graph / Flood Fill

**Difficulty:** Beginner–Intermediate · **Priority:** Very high

#### Core intuition

Treat every valid matrix cell as a vertex and adjacent movement as an edge. No explicit adjacency list is needed.

![Figure 9](images/Graphs_in_Python_Complete_Guide/figure-09.png)

**Figure 9.** Four-directional movement connects the center cell to up, down, left and right neighbors.

#### Direction templates

```python
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
# Eight-directional movement
directions8 = [
    (dr, dc)
    for dr in [-1, 0, 1]
    for dc in [-1, 0, 1]
    if (dr, dc) != (0, 0)
]
```

#### Classic problem: Number of Islands

Given land (1) and water (0), count disconnected islands.

![Figure 10](images/Graphs_in_Python_Complete_Guide/figure-10.png)

**Figure 10.** Four colored islands under four-directional connectivity; blue cells are water.

```python
def num_islands(grid):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    islands = 0
    def dfs(r, c):
        if not (0 <= r < rows and 0 <= c < cols):
            return
        if grid[r][c] != "1":
            return
        grid[r][c] = "0"
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                dfs(r, c)
    return islands
```

This version mutates a grid of string cells; use a visited set if the input must remain unchanged. Time O(R × C); worst-case recursion space O(R × C).

**Practice:** 733 Flood Fill; 200 Number of Islands; 695 Max Area of Island; 130 Surrounded Regions; 417 Pacific Atlantic Water Flow; 1020 Number of Enclaves.

### Pattern 5: Multi-Source BFS

**Difficulty:** Intermediate · **Priority:** Very high

#### Core intuition

Initialize the queue with all starting vertices simultaneously to find the minimum distance to the nearest source in one traversal.

**Recognition signals:** Simultaneous infection, fire spreading, nearest hospital, nearest zero, rotting oranges, or multiple starting points.

![Figure 11](images/Graphs_in_Python_Complete_Guide/figure-11.png)

**Figure 11.** Two rotten sources spread simultaneously. F = fresh, R = rotten, — = empty. All reachable oranges rot after three minutes.

#### General template

```python
from collections import deque
def multi_source_bfs(graph, sources):
    distance = {}
    queue = deque()
    for source in sources:
        distance[source] = 0
        queue.append(source)
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)
    return distance
```

#### Rotting Oranges implementation

```python
from collections import deque
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    minutes = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    while queue:
        r, c, minutes = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 1):
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, minutes + 1))
    return minutes if fresh == 0 else -1
```

Time and space: O(R × C). Assumes a nonempty grid.

**Practice:** 994 Rotting Oranges; 542 01 Matrix; 286 Walls and Gates; 1162 As Far from Land as Possible; 1765 Map of Highest Peak.

### Pattern 6: Cycle Detection

**Difficulty:** Intermediate · **Priority:** Very high

Cycle detection differs for directed and undirected graphs.

![Figure 12](images/Graphs_in_Python_Complete_Guide/figure-12.png)

**Figure 12.** Cycle detection uses different visited-state logic for undirected and directed graphs.

#### 6A: Undirected graph — DFS with parent

In a simple undirected graph, an already visited neighbor other than the parent indicates a cycle.

```python
def has_cycle_undirected(graph):
    visited = set()
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    for node in range(len(graph)):
        if node not in visited:
            if dfs(node, -1):
                return True
    return False
```

#### 6B: Directed graph — three-color DFS

**0 — Unvisited** : not discovered

**1 — Visiting** : on the current recursion path

- **2 — Processed** : all outgoing edges explored

State legend. Encountering state 1 proves a directed cycle.

```python
def has_cycle_directed(graph):
    n = len(graph)
    state = [0] * n
    def dfs(node):
        if state[node] == 1:
            return True
        if state[node] == 2:
            return False
        state[node] = 1
        for neighbor in graph[node]:
            if dfs(neighbor):
                return True
        state[node] = 2
        return False
    for node in range(n):
        if state[node] == 0 and dfs(node):
            return True
    return False
```

Both algorithms: O(V + E) time and O(V) auxiliary space. A visited vertex alone does not prove a directed cycle; an edge to the active DFS path does.

**Practice:** 261 Graph Valid Tree; 684 Redundant Connection; 207 Course Schedule; 802 Find Eventual Safe States; 1559 Detect Cycles in 2D Grid.

### Pattern 7: Topological Sort

**Difficulty:** Intermediate · **Priority:** Very high

#### Core intuition

For every directed edge u → v, place u before v. A topological order exists only in a DAG.

**Recognition signals:** Prerequisites, scheduling, build order, dependency resolution, character ordering.

![Figure 13](images/Graphs_in_Python_Complete_Guide/figure-13.png)

**Figure 13.** A and B precede C, which precedes D and E. Multiple valid orders exist.

#### Method A: Kahn's algorithm (BFS)

Calculate indegrees; start with zero-indegree vertices, then remove outgoing dependencies.

```python
from collections import deque
def topological_sort(n, edges):
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    queue = deque(node for node in range(n)
                  if indegree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != n:
        return None  # Cycle exists
    return order
```

#### Dry run

|**Round**|**Available vertices**|**Process**|**Result**|
|---|---|---|---|
|1|A, B|A|A|
|2|B|B|A, B|
|3|C|C|A, B, C|
|4|D, E|D|A, B, C, D|
|5|E|E|A, B, C, D, E|

#### Method B: DFS topological sort

Append vertices after all descendants; reverse the finishing order.

```python
def topo_dfs(graph):
    state = [0] * len(graph)
    order = []
    def dfs(node):
        if state[node] == 1:
            return False
        if state[node] == 2:
            return True
        state[node] = 1
        for neighbor in graph[node]:
            if not dfs(neighbor):
                return False
        state[node] = 2
        order.append(node)
        return True
    for node in range(len(graph)):
        if not dfs(node):
            return None
    return order[::-1]
```

#### Course Schedule example

Prerequisites <mark>`[course, prerequisite]`</mark> become edges from prerequisite to course.

```python
def can_finish(num_courses, prerequisites):
    edges = [(prerequisite, course)
             for course, prerequisite in prerequisites]
    return topological_sort(num_courses, edges) is not None
```

Time O(V + E); auxiliary space O(V) when adjacency is available.

**Practice:** 207 Course Schedule; 210 Course Schedule II; 269 Alien Dictionary; 2115 Find All Possible Recipes from Given Supplies; 1857 Largest Color Value in a Directed Graph.

### Pattern 8: Bipartite Graph (Graph Coloring)

**Difficulty:** Intermediate · **Priority:** High

#### Core intuition

Assign one of two colors to each vertex so each edge connects opposite colors.

![Figure 14](images/Graphs_in_Python_Complete_Guide/figure-14.png)

**Figure 14.** A bipartite graph has no odd-length cycles. The red edge shows a color conflict.

**Recognition signals:** Two teams, incompatible people, grouping enemies, two-coloring, possible bipartition.

```python
from collections import deque
def is_bipartite(graph):
    n = len(graph)
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        queue = deque([start])
        color[start] = 0
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if color[neighbor] == -1:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False
    return True
```

Time O(V + E); auxiliary space O(V).

**Practice:** 785 Is Graph Bipartite?; 886 Possible Bipartition; 2493 Divide Nodes Into the Maximum Number of Groups.

### Pattern 9: Union-Find / Disjoint Set Union (DSU)

**Difficulty:** Intermediate · **Priority:** Very high

#### Core intuition

Maintain connected groups without repeatedly traversing the graph. <mark>`find(x)`</mark> finds a group's representative; <mark>`union(x, y)`</mark> merges groups.

![Figure 15](images/Graphs_in_Python_Complete_Guide/figure-15.png)

**Figure 15.** Union merges sets by connecting their representatives.

#### Two essential optimizations

**Path compression:** Make vertices point directly or more closely to their representative during find. **Union by size:** Attach the smaller tree to the larger tree.

![Figure 16](images/Graphs_in_Python_Complete_Guide/figure-16.png)

**Figure 16.** Path compression flattens parent chains and accelerates future find operations.

#### Reusable DSU class

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.size[root_x] < self.size[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]
        self.components -= 1
        return True
    def connected(self, x, y):
        return self.find(x) == self.find(y)
```

#### Example: Detect a redundant edge

```python
def find_redundant_connection(edges):
    dsu = DSU(len(edges) + 1)
    for u, v in edges:
        if not dsu.union(u, v):
            return [u, v]
```

If union returns False, both nodes were already connected, so adding the edge forms a cycle. This example assumes labels 1 through the number of edges.

|**Operation**|**Complexity**|
|---|---|
|Initialization|O(V)|

|**Operation**|**Complexity**|
|---|---|
|Find|Amortized O(α(V))|
|Union|Amortized O(α(V))|
|Space|O(V)|

The inverse Ackermann function grows extremely slowly. Operations are practically nearly constant time. DSU is useful when adding edges incrementally and repeatedly checking connectivity, but it does not naturally support deletions or shortest paths.

**Practice:** 684 Redundant Connection; 721 Accounts Merge; 947 Most Stones Removed with Same Row or Column; 990 Satisfiability of Equality Equations; 1584 Min Cost to Connect All Points.

## 5. Shortest-path graph patterns

The correct algorithm depends primarily on edge weights and the scope of the shortest-path query.

![Figure 17](images/Graphs_in_Python_Complete_Guide/figure-17.png)

**Figure 17.** Choose shortest-path algorithms using weights, graph structure and the required scope.

### Pattern 10: Dijkstra's Algorithm

**Difficulty:** Intermediate · **Priority:** Very high

#### Core intuition

Always process the vertex with the smallest currently known distance, using a min-heap. All edge weights must be nonnegative.

**Recognition signals:** Minimum travel time, cheapest route with nonnegative costs, network delay, weighted shortest path, minimum total cost to a destination.

![Figure 18](images/Graphs_in_Python_Complete_Guide/figure-18.png)

**Figure 18.**

#### Key concept: Edge relaxation

For edge u → v of weight w, update the distance if traveling through u is cheaper: <mark>`dist[v] = min(dist[v], dist[u] + w)` .</mark>

#### Standard template

```python
import heapq
def dijkstra(n, edges, source):
    graph = [[] for _ in range(n)]
    for u, v, weight in edges:
        graph[u].append((v, weight))
    distance = [float("inf")] * n
    distance[source] = 0
    heap = [(0, source)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distance[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = dist + weight
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
    return distance
```

This builds a directed graph. For an undirected graph, add each reverse edge.

```python
edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2),
         (1, 3, 1), (2, 3, 5)]
print(dijkstra(4, edges, 0))  # [0, 3, 1, 4]
```

#### Recovering the actual shortest path

Maintain a parent array and update it during successful relaxation.

```python
parent = [-1] * n
# Whenever a better distance is found:
parent[neighbor] = node
```

```python
def reconstruct_path(parent, source, target):
    path = []
    node = target
    while node != -1:
        path.append(node)
        if node == source:
            return path[::-1]
        node = parent[node]
    return []
```

**Complexity:** O(V + E log(E + 1)) time with a lazy-duplicate heap; commonly O((V + E) log V) for simple graphs. Space including graph and heap O(V + E).

**Common mistakes:** Negative weights invalidate Dijkstra's guarantee. Do not permanently mark a vertex visited when it is first inserted into the heap; a cheaper route may be discovered later.

**Practice:** 743 Network Delay Time; 1514 Path with Maximum Probability; 1631 Path With Minimum Effort; 778 Swim in Rising Water; 1976 Number of Ways to Arrive at Destination. Some use modified objectives, such as maximizing probability or minimizing the maximum edge cost.

### Pattern 11: 0-1 BFS

**Difficulty:** Intermediate–Advanced · **Priority:** High

#### Core intuition

If edge weights are only 0 or 1, use a deque rather than a heap. Insert a zero-cost neighbor at the front and a unit-cost neighbor at the back.

![Figure 19](images/Graphs_in_Python_Complete_Guide/figure-19.png)

**Figure 19.** Zero-cost transitions receive priority over transitions that increase the distance by one.

```python
from collections import deque
def zero_one_bfs(graph, source):
    n = len(graph)
    distance = [float("inf")] * n
    distance[source] = 0
    queue = deque([(0, source)])
    while queue:
        dist, node = queue.popleft()
        if dist != distance[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = dist + weight
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                if weight == 0:
                    queue.appendleft((new_dist, neighbor))
                else:
                    queue.append((new_dist, neighbor))
    return distance
```

Time O(V + E); auxiliary space O(V + E) with pending deque entries.

**Practice:** 1368 Minimum Cost to Make at Least One Valid Path in a Grid; 2290 Minimum Obstacle Removal to Reach Corner.

### Pattern 12: Bellman-Ford Algorithm

**Difficulty:** Intermediate–Advanced · **Priority:** High

#### Core intuition

Repeatedly relax all edges. Without a reachable negative-weight cycle, a shortest path can be represented using at most V − 1 edges. Bellman-Ford supports negative weights and detects reachable negative cycles.

![Figure 20](images/Graphs_in_Python_Complete_Guide/figure-20.png)

**Figure 20.** Negative edges can reduce total cost. Shortest distances from A are 0, 4, −2, and 1.

#### Standard template

```python
def bellman_ford(n, edges, source):
    distance = [float("inf")] * n
    distance[source] = 0
    for _ in range(n - 1):
        updated = False
        for u, v, weight in edges:
            if distance[u] == float("inf"):
                continue
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
                updated = True
        if not updated:
            break
    # Detect reachable negative cycles
    for u, v, weight in edges:
        if (distance[u] != float("inf")
                and distance[u] + weight < distance[v]):
            return None
    return distance
```

Time O(VE) for edge relaxations, plus O(V) initialization; auxiliary space O(V).

#### Variation: Shortest path with at most K stops

Use a snapshot of the previous distances so a round cannot consume multiple edges. K intermediate stops allow at most K + 1 edges.

```python
def cheapest_flight(n, flights, src, dst, k):
    distance = [float("inf")] * n
    distance[src] = 0
    for _ in range(k + 1):
        previous = distance.copy()
        for u, v, price in flights:
            distance[v] = min(distance[v], previous[u] + price)
    return distance[dst] if distance[dst] != float("inf") else -1
```

**Practice:** 787 Cheapest Flights Within K Stops.

### Pattern 13: Floyd-Warshall Algorithm

**Difficulty:** Intermediate–Advanced · **Priority:** Medium

#### Core intuition

Find shortest distances between all vertex pairs by progressively allowing additional vertices as intermediate stops. This is dynamic programming: <mark>`dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])` .</mark>

![Figure 21](images/Graphs_in_Python_Complete_Guide/figure-21.png)

**Figure 21.** Allowing k as an intermediate vertex improves the distance from i to j.

```python
def floyd_warshall(n, edges):
    distance = [[float("inf")] * n for _ in range(n)]
    for i in range(n):
        distance[i][i] = 0
    for u, v, weight in edges:
        distance[u][v] = min(distance[u][v], weight)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                distance[i][j] = min(
                    distance[i][j],
                    distance[i][k] + distance[k][j]
                )
    return distance
```

Time O(V³), space O(V²). A negative diagonal value indicates a negative cycle; affected pairs have no finite shortest-path value. The intermediate loop <mark>`k`</mark> must be outermost.

**Practice:** 1334 Find the City With the Smallest Number of Neighbors at a Threshold Distance; 2976 Minimum Cost to Convert String I.

### 5.1 Shortest-path algorithms comparison

|**Algorithm**|**Edge weights**|**Time**|
|---|---|---|
|BFS|Equal positive costs|O(V + E)|
|0-1 BFS|0 or 1|O(V + E)|
|Dijkstra|Nonnegative|O((V + E) log V)*|
|Bellman-Ford|Negative allowed|O(VE)|
|Floyd-Warshall|Negative allowed|O(V³)|
|Topological DP|Any weights in a DAG|O(V + E)|

_Standard simple-graph binary-heap bound._

![Figure 22](images/Graphs_in_Python_Complete_Guide/figure-22.png)

**Figure 22.** Illustrative growth, not measured runtime. Cubic all-pairs algorithms grow much faster than traversal and heap algorithms.

## 6. Advanced graph patterns

### Pattern 14: Minimum Spanning Tree (MST)

**Difficulty:** Intermediate–Advanced · **Priority:** High

#### Core intuition

Connect every vertex of a connected undirected graph at the minimum total selected edge weight, without cycles. A spanning tree contains exactly V − 1 edges.

![Figure 23](images/Graphs_in_Python_Complete_Guide/figure-23.png)

**Figure 23.** The MST selects three edges of weights 1, 2 and 3 to connect all four vertices.

**Recognition signals:** Minimum cost to connect cities, lay cables, connect points or build a network.

#### Method A: Kruskal's algorithm

Sort all edges by weight. Add the cheapest edge that does not create a cycle. Use the DSU class from Pattern 9.

```python
def kruskal(n, edges):
    if n == 0:
        return 0
    dsu = DSU(n)
    total_cost = 0
    used_edges = 0
    for u, v, weight in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            total_cost += weight
            used_edges += 1
            if used_edges == n - 1:
                break
    return total_cost if used_edges == n - 1 else -1
```

Time O(V + E log E) for at least two edges. Space O(V + E) including sorted edges.

#### Method B: Prim's algorithm

Grow the tree by repeatedly adding the cheapest edge joining the current tree to an unvisited vertex.

```python
import heapq
def prim(graph):
    if not graph:
        return 0
    visited = set()
    heap = [(0, 0)]
    total_cost = 0
    while heap and len(visited) < len(graph):
        weight, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        total_cost += weight
        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                heapq.heappush(heap, (cost, neighbor))
    return total_cost if len(visited) == len(graph) else -1
```

Time O(V + E log(E + 1)); space O(V + E) with a lazy heap. Both examples use −1 to signal disconnection; if negative weights are allowed, prefer a distinct sentinel such as None to avoid ambiguity.

#### MST vs. shortest path

|**MST**|**Shortest path**|
|---|---|
|Connects every vertex|Connects a source to destinations|
|Minimizes total selected edge cost|Minimizes individual route cost|
|Prim or Kruskal|BFS, Dijkstra, Bellman-Ford|
|Undirected graph|Directed or undirected graph|

**Practice:** 1584 Min Cost to Connect All Points; 1135 Connecting Cities With Minimum Cost; 1168 Optimize Water Distribution in a Village; 1489 Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree.

### Pattern 15: Implicit Graph / State-Space Search

**Difficulty:** Intermediate–Advanced · **Priority:** Very high

#### Core intuition

Vertices may be possible states rather than explicit nodes. Edges are valid operations transforming one state into another.

![Figure 24](images/Graphs_in_Python_Complete_Guide/figure-24.png)

**Figure 24.** Word Ladder is an implicit graph: words are vertices and one-character transformations are edges. Two shortest routes are shown.

**Recognition signals:** Minimum transformations, lock combinations, board configurations, collecting keys, visiting all nodes, changing states.

#### Generic state-space BFS

```python
from collections import deque
def state_space_bfs(start, is_goal, neighbors):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        state, steps = queue.popleft()
        if is_goal(state):
            return steps
        for next_state in neighbors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, steps + 1))
    return -1
```

#### Expanded state

The current vertex alone may be insufficient. Include everything that affects future decisions.

```python
state = (row, col, remaining_obstacles)
state = (node, visited_mask)
```

![Figure 25](images/Graphs_in_Python_Complete_Guide/figure-25.png)

**Figure 25.** The same physical position can correspond to distinct states when remaining obstacle removals differ.

Complexity depends on reachable states and transitions, not only physical positions. A grid with up to K units of a resource can have O(R × C × (K + 1)) states.

**Practice:** 752 Open the Lock; 127 Word Ladder; 773 Sliding Puzzle; 1293 Shortest Path in a Grid with Obstacles Elimination; 847 Shortest Path Visiting All Nodes; 864 Shortest Path to Get All Keys.

**Optimization:** Bidirectional BFS expands frontiers from both endpoints for single-source, single-target unweighted searches. In directed graphs the target-side search must use reversed transitions.

### Pattern 16: Graph Backtracking

**Difficulty:** Intermediate · **Priority:** High

#### Core intuition

Explore every valid path, undo the current choice, and try the next one. Backtracking typically uses path-local rather than global visited tracking.

**Recognition signals:** All possible paths, route enumeration, combinations of valid transitions, every solution.

#### Generic template: All simple paths

```python
def all_paths(graph, source, target):
    result = []
    path = [source]
    visited = {source}
    def backtrack(node):
        if node == target:
            result.append(path.copy())
            return
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                path.append(neighbor)
                backtrack(neighbor)
                path.pop()
                visited.remove(neighbor)
    backtrack(source)
    return result
# Choose
visited.add(neighbor)
# Explore
backtrack(neighbor)
# Undo
visited.remove(neighbor)
```

Potentially exponential or factorial time. O(V) auxiliary recursion and current-path space, excluding output.

**Practice:** 797 All Paths From Source to Target; 79 Word Search; 980 Unique Paths III; 1219 Path with Maximum Gold.

### Pattern 17: Dynamic Programming on Graphs / DAGs

**Difficulty:** Advanced · **Priority:** High

#### Core intuition

Process vertices in topological order when dependencies are acyclic, so all prerequisite states are computed before dependent states.

**Applications:** Longest path in a DAG, number of routes, earliest task completion, minimum cost, critical path scheduling.

![Figure 26](images/Graphs_in_Python_Complete_Guide/figure-26.png)

**Figure 26.** The longest path from A to D is A → C → D, with total weight 11.

#### Longest-path template

Use <mark>`topological_sort`</mark> from Pattern 7.

```python
def longest_path_dag(n, edges, source):
    graph = [[] for _ in range(n)]
    for u, v, weight in edges:
        graph[u].append((v, weight))
    order = topological_sort(n, [(u, v) for u, v, w in edges])
    if order is None:
        raise ValueError("Graph must be a DAG")
    dp = [float("-inf")] * n
    dp[source] = 0
    for u in order:
        if dp[u] == float("-inf"):
            continue
        for v, weight in graph[u]:
            dp[v] = max(dp[v], dp[u] + weight)
    return dp
```

#### Counting paths in a DAG

```python
dp = [0] * n
dp[source] = 1
for u in order:
    for v in graph[u]:  # Unweighted adjacency list
        dp[v] += dp[u]
```

Time O(V + E) arithmetic operations; space O(V + E) including graph storage.

|**Goal**|**Transition**|
|---|---|
|Count paths|`dp[v] += dp[u]`|
|Shortest path|`dp[v] = min(dp[v], dp[u] + w)`|
|Longest path|`dp[v] = max(dp[v], dp[u] + w)`|

Shortest and longest paths in a DAG can handle negative weights because cycles are impossible.

**Practice:** 329 Longest Increasing Path in a Matrix; 2050 Parallel Courses III; 1857 Largest Color Value in a Directed Graph; 2328 Number of Increasing Paths in a Grid.

### Pattern 18: Strongly Connected Components (SCC)

**Difficulty:** Advanced · **Priority:** Medium

#### Core intuition

Two directed vertices are strongly connected if each can reach the other. An SCC is a maximal group with mutual reachability.

![Figure 27](images/Graphs_in_Python_Complete_Guide/figure-27.png)

**Figure 27.** Three strongly connected components: {A, B, C}, {D, E}, {F}. Contracting each component produces a DAG.

#### Kosaraju's algorithm

First traverse the original graph and record finishing order. Then reverse all edges and traverse in decreasing finishing order.

```python
def strongly_connected_components(graph):
    n = len(graph)
    visited = set()
    order = []
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        order.append(node)
    for node in range(n):
        if node not in visited:
            dfs(node)
    reverse_graph = [[] for _ in range(n)]
    for u in range(n):
        for v in graph[u]:
            reverse_graph[v].append(u)
    visited.clear()
    components = []
    def collect(node, component):
        visited.add(node)
        component.append(node)
        for neighbor in reverse_graph[node]:
            if neighbor not in visited:
                collect(neighbor, component)
    for node in reversed(order):
        if node not in visited:
            component = []
            collect(node, component)
            components.append(component)
    return components
```

Time and space O(V + E). Tarjan's SCC algorithm is an alternative using a single DFS, discovery timestamps, low-link values and an active stack.

**Practice:** CSES Planets and Kingdoms, Flight Routes Check, Coin Collector.

### Pattern 19: Bridges and Articulation Points

**Difficulty:** Advanced · **Priority:** Medium

#### Core intuition

A bridge is an edge whose removal increases the number of connected components. An articulation point is a vertex whose removal does the same.

![Figure 28](images/Graphs_in_Python_Complete_Guide/figure-28.png)

**Figure 28.** Removing the red bridge C–D disconnects the graph. C and D are articulation vertices.

#### Key concepts

<mark>`discovery[u]`</mark> records when u was first visited. <mark>`low[u]`</mark> records the earliest discovery time reachable from the DFS subtree of u via tree edges and at most one back edge. For a tree edge u → v, a bridge exists when <mark>`low[v] > discovery[u]`</mark> .

#### Python template

```python
def find_critical_connections(n, edges):
    graph = [[] for _ in range(n)]
    for edge_id, (u, v) in enumerate(edges):
        graph[u].append((v, edge_id))
        graph[v].append((u, edge_id))
    discovery = [-1] * n
    low = [-1] * n
    timer = 0
    bridges = []
    articulation = set()
    def dfs(u, parent_edge):
        nonlocal timer
        discovery[u] = low[u] = timer
        timer += 1
        children = 0
        for v, edge_id in graph[u]:
            if edge_id == parent_edge:
                continue
            if discovery[v] == -1:
                children += 1
                dfs(v, edge_id)
                low[u] = min(low[u], low[v])
                if low[v] > discovery[u]:
                    bridges.append((u, v))
                if parent_edge != -1 and low[v] >= discovery[u]:
                    articulation.add(u)
            else:
                low[u] = min(low[u], discovery[v])
        if parent_edge == -1 and children > 1:
            articulation.add(u)
    for node in range(n):
        if discovery[node] == -1:
            dfs(node, -1)
    return bridges, articulation
```

Parent edge IDs handle parallel edges correctly. Time and space O(V + E), including adjacency.

**Practice:** LeetCode 1192 Critical Connections in a Network; CSES Necessary Roads.

### Pattern 20: Eulerian Path and Circuit

**Difficulty:** Advanced · **Priority:** Medium

#### Core intuition

An Eulerian path uses every edge exactly once; vertices may be revisited. An Eulerian circuit starts and ends at the same vertex.

![Figure 29](images/Graphs_in_Python_Complete_Guide/figure-29.png)

**Figure 29.** Every edge is used exactly once. Vertices B and C have odd degree and are the two endpoints.

#### Conditions for undirected graphs

All non-isolated vertices must belong to one connected component.

|**Odd-degree vertices**|**Result**|
|---|---|
|0|Eulerian circuit exists|
|2|Open Eulerian path exists|
|More than 2|No Eulerian path|

#### Hierholzer's algorithm

Follow unused edges; when no outgoing edges remain, append the vertex and backtrack. This implementation assumes a directed graph and a valid starting vertex.

```python
def eulerian_path(n, edges, start):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
    stack = [start]
    path = []
    while stack:
        node = stack[-1]
        if graph[node]:
            stack.append(graph[node].pop())
        else:
            path.append(stack.pop())
    if len(path) != len(edges) + 1:
        return []
    return path[::-1]
```

The directed graph must meet indegree, outdegree and connectivity conditions; length alone does not validate arbitrary inputs. Time and space O(V + E).

#### Eulerian vs. Hamiltonian path

|**Eulerian path**|**Hamiltonian path**|
|---|---|
|Visits every edge exactly once|Visits every vertex exactly once|
|Linear-time algorithms|NP-complete decision problem in general|
|Hierholzer's algorithm|Often backtracking or bitmask DP|

**Practice:** 332 Reconstruct Itinerary; 2097 Valid Arrangement of Pairs; 753 Cracking the Safe.

## 7. How to recognize graph patterns

### 7.1 Master decision tree

![Figure 30](images/Graphs_in_Python_Complete_Guide/figure-30.png)

**Figure 30.** Pattern-selection roadmap organized by problem objective.

### 7.2 Keyword-to-pattern mapping

|**Problem keyword**|**Think about**|
|---|---|
|Reachable|DFS / BFS|
|Path exists|DFS / BFS / DSU|
|Number of groups|Connected Components|
|Islands|Grid DFS / BFS|
|Minimum moves|BFS|
|Nearest source|Multi-Source BFS|
|Spread simultaneously|Multi-Source BFS|
|Prerequisites|Topological Sort|
|Dependency order|Topological Sort|
|Circular dependency|Directed Cycle Detection|
|Redundant connection|Union-Find|
|Divide into two teams|Bipartite Graph|
|Cheapest weighted route|Dijkstra / Bellman-Ford|
|At most K stops|Bellman-Ford / State-Space Search|
|Connect every city cheaply|MST|
|All possible routes|Backtracking|
|Longest increasing path|DAG DP|
|Mutually reachable|SCC|
|Critical connection|Bridges|
|Use every ticket|Eulerian Path|

Keywords are clues, not guarantees. Verify the structure and constraints.

## 8. Step-by-step problem-solving framework

###### 01 · Identify vertices

What represents a node: person, cell, course, word, location, or complete state?

###### 02 · Identify edges

What relationship or valid operation connects vertices?

###### 03 · Classify the graph

Directed, undirected, weighted, unweighted, cyclic, acyclic, explicit or implicit?

###### 04 · Identify the objective

Reachability, distance, connectivity, ordering, minimum cost or all paths?

###### 05 · Select the algorithm

Match objective and graph properties to a pattern.

###### 06 · Define visited state

Vertex, recursion state, distance, configuration or DSU representative?

###### 07 · Check constraints and edge cases

Recursion depth, disconnected graphs, cycles, negative edges, state-space size.

###### 08 · Analyze time and space

Include construction, traversal, auxiliary structures and output size.

Workflow diagram. Apply these steps before implementing an unfamiliar graph problem.

### Worked pattern-recognition examples

|**Problem**|**Graph modeling**|**Pattern**|
|---|---|---|
|Number of Islands|Cells are nodes; adjacent land forms edges|Components|
|Course Schedule|Courses are nodes; prerequisites are directed edges|Topological Sort|
|Network Delay Time|Computers are nodes; times are weights|Dijkstra|
|Rotting Oranges|Cells are nodes; infection spreads to neighbors|Multi-Source BFS|
|Accounts Merge|Accounts or emails are nodes; shared emails connect them|Union-Find|
|Open the Lock|Combinations are nodes; rotations are edges|State-Space BFS|
|Min Cost to Connect All Points|Points are nodes; distances are weights|MST|

## 9. The most important concept: Visited state

Correctly defining visited state simplifies many graph problems.

|**Pattern**|**State tracking**|
|---|---|
|DFS / BFS|`visited = set()`|
|Grid traversal|Visited cells or mutated grid|
|Undirected cycle|Visited nodes and parent|
|Directed cycle|Three-color state|
|Topological sort|Indegree or DFS state|
|Bipartite graph|Two-color array|
|Dijkstra / Bellman-Ford|Best-known distances|
|Union-Find|Parent and size arrays|
|Backtracking|Current path's visited set|
|State-space search|Complete state tuple|
|DAG DP|Computed DP values|
|Eulerian path|Used edges|

### Global visited vs. path-local visited

![Figure 31](images/Graphs_in_Python_Complete_Guide/figure-31.png)

**Figure 31.** Global visited retains discovered nodes; path-local visited removes nodes when backtracking to enumerate alternative paths.

Global visited is suited for reachability and connected components. Path-local visited is suited for enumerating different simple paths; remove a vertex from the set when backtracking.

## 10. Graph complexity cheat sheet

Assumes adjacency-list or edge-list representation. Space includes graph storage unless otherwise noted.

|**Algorithm**|**Time**|**Space**|
|---|---|---|
|DFS|O(V + E)|O(V + E)|

|**Algorithm**|**Time**|**Space**|
|---|---|---|
|BFS|O(V + E)|O(V + E)|
|Connected Components|O(V + E)|O(V + E)|
|Grid Traversal|O(RC)|O(RC)|
|Multi-Source BFS|O(V + E)|O(V + E)|
|Cycle Detection|O(V + E)|O(V + E)|
|Topological Sort|O(V + E)|O(V + E)|
|Bipartite Check|O(V + E)|O(V + E)|
|DSU Operation|O(α(V)) amortized|O(V)|
|Dijkstra*|O((V + E) log V)|O(V + E)|
|0-1 BFS|O(V + E)|O(V + E)|
|Bellman-Ford|O(VE)|O(V) auxiliary|
|Floyd-Warshall|O(V³)|O(V²)|
|Kruskal*|O(V + E log E)|O(V + E)|
|Prim*|O((V + E) log V)|O(V + E)|
|Graph Backtracking|Output-dependent, potentially factorial|O(V) auxiliary|
|DAG DP|O(V + E)|O(V + E)|
|SCC|O(V + E)|O(V + E)|
|Bridges|O(V + E)|O(V + E)|
|Hierholzer|O(V + E)|O(V + E)|

_Conventional bounds for nontrivial simple graphs. Multigraphs may need edge-based heap/sorting bounds._

#### Understanding constraints

|**Approximate input size**|**Algorithms worth considering**|
|---|---|
|V ≤ 10|Exhaustive search / permutations|
|V ≤ 20|Bitmask DP|
|V ≤ 100|Floyd-Warshall|
|V around 500|Consider cubic algorithms carefully|
|V, E around 100,000|BFS, DFS, DSU, Topological Sort|
|V, E around 100,000 with weights|Dijkstra, Prim, Kruskal|

General guidelines, not guaranteed runtime limits. Feasibility depends on edge count, implementation, time limits and state-space size.

## 11. Common mistakes in graph problems

|**Mistake**|**Correct approach**|
|---|---|
|Forgetting visited tracking|Prevent repeated exploration|
|DFS for shortest unweighted path|Use BFS|
|BFS for arbitrary weighted paths|Use an appropriate weighted algorithm|
|Marking BFS nodes too late|Mark on enqueue|
|Marking Dijkstra nodes permanently on insertion|Allow improvements|
|Ignoring disconnected components|Iterate over all vertices|
|Forgetting reverse undirected edges|Add both directions|
|Adding reverse directed edges|Respect direction|
|Ordinary visited logic for directed cycles|Three-color DFS|
|Topological sort on cyclic graph|Detect cycles|
|Dijkstra with negative weights|Bellman-Ford or other valid algorithm|
|Queue using list<br>`pop(0)`|Use<br>`collections.deque`|
|Ignoring recursion depth|Prefer iterative deep traversal|
|Mutating inputs unnecessarily|Separate visited storage|
|Confusing MST and shortest path|Distinguish network and route cost|
|Incomplete state tracking|Include all variables affecting transitions|
|Ignoring isolated vertices|Initialize full vertex count|

## 12. Python graph toolkit

```python
from collections import deque, defaultdict
import heapq
```

|**Python structure**|**Application**|
|---|---|
|`list`|Stack, adjacency list|
|`set`|Visited tracking|
|`dict`|Arbitrary labels and distances|
|`defaultdict(list)`|Adjacency lists|

|**Python structure**|**Application**|
|---|---|
|`deque`|BFS and 0-1 BFS|
|`heapq`|Dijkstra and Prim|
|`tuple`|Hashable coordinates and states|
|`float("inf")`|Initial unreachable distance|
|`enumerate()`|Edge identifiers|

#### Essential snippets

```python
# Stack
stack = []
stack.append(node)
node = stack.pop()
# Queue
queue = deque()
queue.append(node)
node = queue.popleft()
# Priority queue
heap = []
heapq.heappush(heap, (distance, node))
distance, node = heapq.heappop(heap)
# Adjacency list
graph = defaultdict(list)
graph[u].append(v)
# Weighted adjacency list
graph[u].append((v, weight))
# State tracking
visited = set()
visited.add((row, col, remaining))
```

For heap entries with arbitrary node objects, use a unique numeric tie-breaker if the objects cannot be compared when priorities are equal.

## 13. Recommended graph practice roadmap

Complete the 35 problems in pattern groups. Mark the checkboxes as you solve them.

|**Practice progress: ____ / 35**|
|---|

**Stage 1 — Graph fundamentals**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||1971. Find if Path Exists in Graph|Easy|

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||733. Flood Fill|Easy|
||841. Keys and Rooms|Medium|
||200. Number of Islands|Medium|
||695. Max Area of Island|Medium|
||547. Number of Provinces|Medium|
||133. Clone Graph|Medium|

#### Stage 2 — BFS and grid patterns

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||994. Rotting Oranges|Medium|
||542. 01 Matrix|Medium|
||1091. Shortest Path in Binary Matrix|Medium|
||752. Open the Lock|Medium|
||130. Surrounded Regions|Medium|
||417. Pacific Atlantic Water Flow|Medium|
||127. Word Ladder|Hard|

#### Stage 3 — Dependencies and connectivity

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||207. Course Schedule|Medium|
||210. Course Schedule II|Medium|
||785. Is Graph Bipartite?|Medium|
||886. Possible Bipartition|Medium|
||684. Redundant Connection|Medium|
||721. Accounts Merge|Medium|
||802. Find Eventual Safe States|Medium|

#### Stage 4 — Weighted graph algorithms

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||743. Network Delay Time|Medium|
||787. Cheapest Flights Within K Stops|Medium|
||1631. Path With Minimum Effort|Medium|

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||1584. Min Cost to Connect All Points|Medium|
||1334. Find the City With the Smallest Number of Neighbors at a Threshold<br>Distance|Medium|
||1368. Minimum Cost to Make at Least One Valid Path in a Grid|Hard|
||2290. Minimum Obstacle Removal to Reach Corner|Hard|

**Stage 5 — Advanced graph problems**

|**Done**|**Problem**|**Difficulty**|
|---|---|---|
||797. All Paths From Source to Target|Medium|
||329. Longest Increasing Path in a Matrix|Hard|
||847. Shortest Path Visiting All Nodes|Hard|
||1192. Critical Connections in a Network|Hard|
||1293. Shortest Path in a Grid with Obstacles Elimination|Hard|
||332. Reconstruct Itinerary|Hard|
||1857. Largest Color Value in a Directed Graph|Hard|

## 14. Suggested 14-day study plan

|**Day**|**Topic**|**Focus**|
|---|---|---|
|1|Graph fundamentals|Representations, terminology|
|2|DFS and BFS|Traversal templates|
|3|Connected Components|Provinces, reachability|
|4|Grid Graphs|Islands, flood fill|
|5|Multi-Source BFS|Infection and distance|
|6|Cycle Detection|Directed and undirected|
|7|Topological Sort|Prerequisites|
|8|Bipartite Graph and DSU|Coloring and connectivity|
|9|Dijkstra|Weighted shortest paths|
|10|Advanced shortest paths|0-1 BFS, Bellman-Ford, Floyd-Warshall|
|11|MST|Prim and Kruskal|
|12|State-Space Search|Implicit graphs, backtracking|
|13|DAG DP and advanced graphs|SCC, bridges, Eulerian paths|

|**Day**|**Topic**|**Focus**|
|---|---|---|
|14|Mixed revision|Solve without pattern hints|

Identify the graph model and algorithm before writing code. Reproduce the templates without looking at solutions.

## 15. Final revision cheat sheet

|**Pattern**|**Mental model**|**Tool**|
|---|---|---|
|DFS|Go deep, then backtrack|Stack / recursion|
|BFS|Explore nearest nodes first|Queue|
|Connected Components|Start from each unvisited node|Outer loop + DFS/BFS|
|Grid Graph|Valid cells are vertices|Directions + traversal|
|Multi-Source BFS|Start from all sources|Multi-source queue|
|Cycle Detection|Non-parent visited neighbor / back edge|Parent / three colors|
|Topological Sort|Prerequisites before dependents|Indegree / finish order|
|Bipartite Graph|Opposite colors for neighbors|Two-color BFS/DFS|
|Union-Find|Merge and query groups|Parent + size|
|Dijkstra|Minimum tentative distance|Min-heap|
|0-1 BFS|Prioritize zero-cost edges|Deque|
|Bellman-Ford|Repeated edge relaxation|Edge list|
|Floyd-Warshall|Allow intermediates progressively|2D DP|
|MST|Minimum total connection cost|DSU / min-heap|
|State-Space Search|Complete configurations as nodes|BFS + state tuples|
|Graph Backtracking|Explore, undo, repeat|Recursion + path|
|DAG DP|Process dependencies in order|Topological sort + DP|
|SCC|Group mutually reachable vertices|DFS finishing order|
|Bridges|Edges without alternative connections|Discovery + low-link|
|Eulerian Path|Consume every edge once|Stack + edge removal|

## 16. Graph mastery checklist

- I can model a real-world problem as vertices and edges.

- I can construct directed, undirected, and weighted adjacency lists.

- I can write recursive and iterative DFS without reference.

- I can write BFS and calculate shortest unweighted distances.

- I can identify and count connected components.

- I can solve matrix problems without building an explicit graph.

- I understand multi-source BFS.

- I can detect directed and undirected cycles.

- I can implement Kahn’s topological sorting algorithm.

- I can check whether a graph is bipartite.

- I can implement DSU with both optimizations.

- I can implement Dijkstra using heapq.

- I understand when to use 0-1 BFS, Bellman-Ford, and Floyd-Warshall.

- I can implement Kruskal’s and Prim’s algorithms.

- I can recognize implicit graphs and expanded states.

- I understand path-local vs. global visited tracking.

- I can combine topological sorting with DP.

- I understand SCC, bridges, and Eulerian paths.

- I can analyze graph time and space complexity.

- I can recognize the correct graph pattern without hints.

## 17. Final mental model

|**Question**|**Determines**|
|---|---|
|What are my vertices?|Graph modeling|
|What are my edges?|Valid transitions|
|What are my edge weights?|Shortest-path algorithm|
|What information must I track?|Visited state / DP state|
|What am I trying to optimize or discover?|Graph pattern|

![Figure 32](images/Graphs_in_Python_Complete_Guide/figure-32.png)

**Figure 32.** Suggested learning priorities for general DSA and coding interview preparation, not measured problem frequencies.

**The golden rule of graph problems:** First model the problem as a graph. Then identify what you need to discover or optimize. The correct algorithm follows from the graph's properties and the objective.

Scheduling courses, spreading infections, transforming words, connecting cities and navigating matrices become variations of the same reusable graph patterns.
