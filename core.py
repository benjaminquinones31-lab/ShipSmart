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

    # Build a lookup from tracking number to order.
    index = {} 
    duplicates = [] 

    # The tracking number is the key, and the whole order is the value.
    for record in records: 
        value = record[key] 
        if value in index: 
            # Log the duplicates and keep the first order in the index
            duplicates.append(value)
        else: 
            index[value] = record 
    return index, duplicates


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
     
    if len(items) <= 1: 
        return items.copy()
    # Split the list so each half can be sorted on its own. 
    middle = len(items) // 2 
    left = items[:middle] 
    right = items[middle:] 
    left = merge_sort(left, key) 
    right = merge_sort(right, key) 

    merged = [] 
    left_pos = 0  
    right_pos = 0 

    while left_pos < len(left) and right_pos < len(right): 
        # On a tie, take the left item first to keep the same order.
        if key(left[left_pos]) <= key(right[right_pos]): 
            merged.append(left[left_pos]) 
            left_pos += 1 
        else: 
            merged.append(right[right_pos]) 
            right_pos += 1 
    # One half is empty. The remaining items in the other half are already sorted.
    merged.extend(left[left_pos:]) 
    merged.extend(right[right_pos:]) 
    return merged 


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo = 0 
    hi = len(sorted_items) 
    while lo < hi: 
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) < target: 
            lo = mid + 1 
        else: 
            # Keep the middle index as a possible answer, but check for an earlier one.
            hi = mid 
    return lo 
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
        self._a = []         
        self._count = 0       

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""

        # The arrival number breaks ties between orders with the same priority.
        entry = (priority, self._count, item) 
        self._a.append(entry) 
        self._count += 1 

        # Move the new order up until its parent already comes first.
        pos = len(self._a) - 1 
        while pos > 0: 
            parent = (pos - 1) // 2 
            if self._a[parent][:2] <= self._a[pos][:2]: 
                break 
            self._a[pos], self._a[parent] = self._a[parent], self._a[pos]
            pos = parent 
            

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if len(self._a) == 0:
            raise IndexError("Cannot peek into an empty heap") 

        # The next order is at index 0. The caller only needs the item and priority.
        priority, _, item = self._a[0] 
        return priority, item 

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        # Save the order to return before arranging the heap.
        next_order = self.peek() 
        last_entry = self._a.pop() 

        if len(self._a) == 0:
            return next_order 
        
        # Move the last entry to the top, then work it down into place.
        self._a[0] = last_entry 
        pos = 0 
        while 2 * pos + 1 < len(self._a):
            left = 2 * pos + 1 
            right = left + 1 
            smaller = left 

            # Choose which child should come first in the packing queue.
            if right < len(self._a) and self._a[right][:2] < self._a[left][:2]: 
                smaller = right 
            if self._a[pos][:2] <= self._a[smaller][:2]: 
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
    ) 
    # highest first ratio is used by negative sign

    # return chosen_ids, total_value, total_weight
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

    # Find the root to see which component it belongs to
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Union two components to connect
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        # if already connected, adding an edge creates a cycle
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

    # from cheapest to most expensive edges
    for u, v, cost in edges_cost:

        # if it connects different components, add an edge
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost

            # Stop when tree has n-1 edges
            if len(tree_edges) == len(nodes) - 1:
                break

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
    # Check for empty patterns and if values are equal
    if pattern == "": 
        return []
    
    # Build a table from the pattern. 
    # Each entry tells us how many letters at the end to start a new match.
    fail = [0] * len(pattern)
    matched = 0

    #Start at the send letter, the first entry is always 0
    for i in range(1, len(pattern)):

        #If the letters are different use the table to try a shorter match
        while matched > 0 and pattern[i] != pattern[matched]:
            matched = fail[matched - 1]  

        # If the letters match, resuce one more letter    
        if pattern[i] == pattern[matched]:
                matched += 1
        fail[i] = matched

    matches = [] # Starting position of complete matches
    matched = 0 # Number of pattern letters matched so far 

    # Read the delivery note one letter at a time.
    for i in range(len(text)):

        # On a mismatch, try a shorter match while staying on the same text character
        while matched > 0 and text[i] != pattern[matched]:
            matched = fail[matched - 1] # Try a shorter match at the same position

        # Does the current text character match the next pattern letter
        if text[i] == pattern[matched]:
            matched += 1 # One or more letters matched

        # Once every letter matches, record where the match started.
        if matched == len(pattern):
            start = i - len(pattern) + 1 # Find where the match began.
            matches.append(start) # Save its starting index.

            # Keep any ending that can start the next match to catch overlaps
            matched = fail[matched - 1] # Keep any letters that can start the next match
    
    # Return all starting positions
    return matches
        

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
     # If there are no stops, return to the starting location.
    if len(stops) == 0:
            return [start], 0
    
    order = None
    cost = float("inf")
    
        # Try every possible arrangement of stops.
    for arrangement in permutations(stops):
    
            # Create a tour at the start
            tour_start = [start] + list(arrangement)
    
            # Calculate the total travel cost.
            travel_cost = tour_cost(tour_start, dist)
    
            # if it has a lower cost, keep it.
            if travel_cost < cost:
                cost = travel_cost
                order = tour_start
    
    return order, cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if len(stops) == 0:
        return [start], 0

    route = [start]
    current_location = start
    
    unvisited = stops.copy()  # Create a copy of stops to track unvisited locations

    while unvisited:
        closest_stop = min(unvisited, key=lambda stop: dist[current_location][stop])
        route.append(closest_stop)
        current_location = closest_stop
        unvisited.remove(closest_stop)

    improved = True
    while improved:
        improved = False
        for i in range(1, len(route) - 1):
            for j in range(i + 1, len(route)):
                candidate = route.copy()
                candidate[i:j + 1] = reversed(candidate[i:j + 1])
                if tour_cost(candidate, dist) < tour_cost(route, dist):
                    route = candidate
                    improved = True

    return route, tour_cost(route, dist)
                    
    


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
