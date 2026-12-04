"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {} # Keep the first record for each key value in a dictionary
    duplicates = [] # Keep track of duplicate key values in a list

    for record in records: # Goes through every record to build the index.
        value = record[key] # Read the tracking number from the current order.
        if value in index:  # Checks if dictionary already has a record under this value
            duplicates.append(value) # Adds the repeat to the list
        else: 
            #First time seeing this value, add it to the dictionary
            index[value] = record # Save the whole order under its tracking number
    return index, duplicates #After checking every record, return both results 


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    if len(items) <= 1: # Does the list have 1 or 0 items
        return items.copy() #Returns new list 
    middle = len(items) // 2 #Finds the middle index of the list
    left = items[:middle] #Take everything before the middle
    right = items[middle:] #Take everything at and after the middle
    left = merge_sort(left, key) #Sort left side using the same key
    right = merge_sort(right, key) #Sort right side using the same key

    merged = [] #Create a new list to hold the sorted items
    left_pos = 0 #Position of the next unused item in the left 
    right_pos = 0 #Position of the next unused item in the right

    while left_pos < len(left) and right_pos < len(right): #While there are still items in both lists
        if key(left[left_pos]) <= key(right[right_pos]): #Compare keys if they tie, take the left one first
            merged.append(left[left_pos]) #Add the left item to the merged list
            left_pos += 1 #Move to the next item in the left list
        else: #If the right item is smaller than the left item
            merged.append(right[right_pos]) #Add the right item to the merged list
            right_pos += 1 #Move to the next item in the right list

    merged.extend(left[left_pos:]) #Add any remaining items from the left list
    merged.extend(right[right_pos:]) #Add any remaining items from the right list
    return merged #Return the new sorted list


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo = 0 #Start at first index
    hi = len(sorted_items) #Start at the length of the list
    while lo < hi: #While the lower bound is less than the upper bound
        mid = (lo + hi) // 2 #Find the middle index
        if key(sorted_items[mid]) < target: #If the middle item is less than the target
            lo = mid + 1 #Skip middle item and search to its right
        else: #If the middle item is greater than or equal to the target
            hi = mid #This index could be the answer, check the left side for a smaller index
    return lo # The first position where the value is at least the target.
# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        entry = (priority, self._count, item) #Save priority, arrival number , and order together
        self._a.append(entry) #Add New entry at the end of list
        self._count += 1 # Give the next order a new arrival number

        pos = len(self._a) - 1 # New order is at the last index
        while pos > 0: # Index 0 is the top, stop when we reach it
            parent = (pos - 1) // 2 #Find the index directly above this order
            if self._a[parent][:2] <= self._a[pos][:2]: # Compare priority first, if they tie, earlier arrival goes first.
                break # The parent goes first, so stop moving the new order up.
            self._a[pos], self._a[parent] = self._a[parent], self._a[pos] # Swap the two orders
            pos = parent # Follow the new order to its new position
            

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if len(self._a) == 0:
            raise IndexError("Cannot peek into an empty heap") # If there are no orders raise IndexError
        priority, _, item = self._a[0] # Read the to entry, the _ ignores the arrival number
        return priority, item # Return the priority and order without removing it

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        next_order = self.peek() # Get the top order without removing it
        last_entry = self._a.pop() # Remove the last entry from the list

        if len(self._a) == 0:
            return next_order # Only one order in the queue

        self._a[0] = last_entry # Replace the top order with the entry we took from the end
        pos = 0 # The entry we moved from the end is now at the top
        while 2 * pos + 1 < len(self._a): # Does this entry have a child ?
            left = 2 * pos + 1 # Index of the left child
            right = left + 1 # Index of the right child
            smaller = left # Start with left child
            if right < len(self._a) and self._a[right][:2] < self._a[left][:2]: # If the right child exists and goes first choose it
                smaller = right # 
            if self._a[pos][:2] <= self._a[smaller][:2]: # If the current entry goes first, stop moving it down
                break
            self._a[pos], self._a[smaller] = self._a[smaller], self._a[pos]
            pos = smaller

        return next_order

        

# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    #arrange items by value to weight ratio
    order_items = merge_sort(
        items,key=lambda item: -(item["value"]/ item["weight"])
    ) # highest first ratio is used by negative sign

    #return chosen_ids, total_value, total_weight
    chosen_ids = []
    total_value = 0
    total_weight = 0

    # the for loop checks whether each item fits
    for item in order_items:
        weight = item["weight"]
        value = item["value"]

    #If item fits within capacity, take every item
    if total_weight + weight <= capacity:
        chosen_ids.append(item["id"])
        total_value += value
        total_weight += weight

    return chosen_ids, total_value, total_weight
    

# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)

    # table with n+1 rows and capacity+1 columns
    # store max value for each item count and capacity
    best = [[0] * (capacity + 1) for _ in range(n+1)]

    for i in range(1,n+1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        # for every item, calculate 2 possible outcomes
        for c in range(capacity + 1):

            # 1: Skip the current item
            best[i][c] = best[i - 1][c]

            # 2: if it fits, take the current item
            if weight <= c:
                take = best[i - 1][c - weight] + value

                # Keep whichever option gives the higher value
                if take > best[i][c]:
                    best[i][c] = take

    # Reconstruct the selected items
    chosen_ids = []
    total_weight = 0
    c = capacity

    for i in range(n, 0, -1):
        # If the value changed, the current item was selected
        if best[i][c] != best[i - 1][c]:
            item = items[i - 1]

            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            c -= item["weight"]

    # Reverse the ids to the original item order
    chosen_ids.reverse()

    total_value = best[n][capacity]

    return chosen_ids, total_value, total_weight

# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    # Store the number of hops from the starting node
    distances = {start: 0}

    # Create a queue and add the starting node
    queue = deque([start])

    while queue:
        current = queue.popleft()

        # Check all neighbors of the current node
        for neighbor, weight in graph.get(current, []):

            # Skip a blocked edge in either direction
            if blocked_edge is not None:
                u, v = blocked_edge

                if (current == u and neighbor == v) or \
                   (current == v and neighbor == u):
                    continue

            # Only visit nodes we have not visited
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    # Initialize distance and previous-node dictionaries
    dist = {start: 0}
    prev = {start: None}

    # Add the starting node to the MinHeap
    heap = MinHeap()
    heap.push(0, start)

    while len(heap) > 0:
        current_distance, current = heap.pop()

        # If smallest, remove the node
        if current_distance != dist[current]:
            continue

        # Explore neighboring nodes
        for neighbor, weight in graph.get(current, []):

            new_distance = current_distance + weight

            # If shorter path is found, update distance and previous
            if neighbor not in dist or new_distance < dist[neighbor]:
                dist[neighbor] = new_distance
                prev[neighbor] = current

                # Add updated distance to the heap
                heap.push(new_distance, neighbor)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # sort all edges using merge_sort
    edges_cost = merge_sort(edges, key=lambda edge: edge[2])

    # Node initialized to its own
    parent = {}
    rank = {}

    for node in nodes:
        parent[node] = node
        rank[node] = 0

    # Find the root to see which component a node belongs to
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Union; to connect two different components
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        # if already connected, adding this edge creates a cycle
        if root_u == root_v:
            return False

        # Attach the smaller tree to the larger tree
        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    tree_edges = []
    total_cost = 0

    # See edges from cheapest to most expensive
    for u, v, cost in edges_cost:

        # if it connects different component, add the edge 
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost

            # Stop if tree has n - 1 edges
            if len(tree_edges) == len(nodes) - 1:
                break

    # return edges and total cost
    return tree_edges, total_cost
# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    raise NotImplementedError("Part 7: kmp_search")


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    raise NotImplementedError("Part 8: tour_brute_force")


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    raise NotImplementedError("Part 8: tour_heuristic")


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
