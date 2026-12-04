# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7): Benjamin Quinones
- Student B (Parts 4, 5, 6): Mary Jonn Justiniano
- Why we chose this project (2-3 sentences):

## 2. Links
- Live app (Streamlit Community Cloud): https://
- GitHub repository: https://

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | Go through all the orders to build the index which takes O(n) time. After that, looking up a tracking number is O(1). |
| 2 | merge_sort | O(n log n) | We keep splitting the list in half, which gives us log n levels. At each level, merging the sorted halves takes O(n) time. |
| 2 | lower_bound | O(log n) | We check the middle item of a list that's already sorted and then cut the search range in half each time to find the first order due at or after the target time.|
| 3 | MinHeap.push / pop | O(log n) | An order moves up or down one level at a time in the heap, which has log n levels, so push and pop take O(log n) time. |
| 4 | greedy_select | O(n log n) | Uses merge_sort() to arrange items by their value-to-weight, it loops through the sorted items once to determine which items fit within the capacity. |
| 5 | dp_select | O(n × capacity) | The outer loop processes each item and the inner loop checks every possible capacity, it's calculated in constant time.|
| 6 | bfs_reachable | O(V + E) | Visit each reachable vertex and its nearest adjacent edges, using a queue to process nodes in order. |
| 6 | dijkstra | O((V + E) log V) | Using a priority queue implemented through a minimum binary heap to determine the next closest node. |
| 6 | mst_kruskal | O(E log E) | First sorts all edges by their costs using merge_sort() and Sorting \(E\) edges takes \(O(E log E)) |
| 7 | kmp_search | O(n + m) | We build the failure table in O(m) time and then scan the delivery note in O(n) time. |
| 8 | tour_brute_force | O(n! × n) | Using permutations(stops) to generate every possible ordering of the stops, There are \(n!\) possible arrangements |
| 8 | tour_heuristic | | |

## 5. Doubling test (Speed report tab)
Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:
Merge Sort Doubling Test
| Input size | Seconds | Ratio vs previous |
|---:|---:|---:|
| 2,000  | 0.0035 | — |
| 4,000  | 0.0081 | 2.28 |
| 8,000  | 0.0166 | 2.05 |
| 16,000 | 0.0370 | 2.23 |
| 32,000 | 0.0767 | 2.07 |

When I ran the doubling test for merge sort it took a little more than twice as as long. This matches my Big-O time complexity of O(n log n) because doubling the input size doubles the amount of items to merge and adds another level of merging.


- What ratio do you see when n doubles?
- Does it match your Big-O? If not, why might that be?

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
- In one example, how far was the heuristic from the exact answer?
- In 2-3 sentences: why can't we use brute force for 50 stops?

## 8. Limitations
Two limitations of your app or of the simulated data.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.
