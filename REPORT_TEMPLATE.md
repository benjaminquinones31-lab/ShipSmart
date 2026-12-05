# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7): Benjamin Quinones
- Student B (Parts 4, 5, 6): Mary Jonn Justiniano
- Why we chose this project (2-3 sentences): We chose ShipSmart because the holiday season brings a lot of gift orders, and everyone wants their packages delivered before Christmas. The project connects to real logistics problems, such as looking up orders, prioritizing packages, and planning efficient delivery routes.

## 2. Links
- Live app (Streamlit Community Cloud): https://shipsmart-pabbqjjjzsgkel3wx7qwhp.streamlit.app/
- GitHub repository: https://github.com/benjaminquinones31-lab/ShipSmart

## 3. Self-check result
Paste a screenshot of `python check_project.py` (the summary lines).
![Self-check showing all parts passing](self-check.png)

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
| 8 | tour_heuristic | O(pn^3)  | The nearest neighbor takes O(n^2). Each 2-opt pass checks O(N^2) reversals and recaulcualtes the route in O(n), so each pass is O(n^3).|

## 5. Doubling test (Speed report tab)

Merge Sort Doubling Test
| Input size | Seconds | Ratio vs previous |
|---:|---:|---:|
| 2,000  | 0.0035 | — |
| 4,000  | 0.0081 | 2.28 |
| 8,000  | 0.0166 | 2.05 |
| 16,000 | 0.0370 | 2.23 |
| 32,000 | 0.0767 | 2.07 |

When I ran the doubling test for merge sort it took a little more than twice as long. This matches my Big-O time complexity of O(n log n) because doubling the input size doubles the amount of items to merge and adds another level of merging.


KMP_Search Doubling test
| Input size | Seconds | Ratio vs previous |
|---:|---:|---:|
| 2,000  | 0.0022 | — |
| 4,000  | 0.0044 | 1.99 |
| 8,000  | 0.0086 | 1.94 |
| 16,000 | 0.0181 | 2.12 |
| 32,000 | 0.0343 | 1.89 |

When I ran the doubling test for KMP search, it took almost twice as long. This matches KMP’s expected linear growth because, as the input size doubled, the amount of text the algorithm had to search also doubled.

## 6. Greedy vs dynamic programming
Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.
- Based on our simulated application, we ran greedy selection which produced a total delivery value of 406, while dynamic programming achieved an optimal delivery value of 417. This became a difference of 11 delivery value points. The greedy algorithm performed worse because it selected deliveries based on the highest value-to-weight ratio rather than considering the overall combination of deliveries. Although individual deliveries may have a better value-to-weight ratio, selecting them does not necessarily produce the highest total value within the van's capacity. In comparison, dynamic programming evaluates different combinations of deliveries to determine which selection produces the greatest overall value without exceeding the available capacity. This example demonstrates that greedy algorithms make locally optimal decisions, while dynamic programming can find the globally optimal solution for the 0/1 knapsack problem.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?:
The maximum number of stops the app allowed me to test was 9, and brute force finished in .635 seconds.

- In one example, how far was the heuristic from the exact answer?
For my 9-stop example, the heuristic and brute-force routes both took 95 minutes, so they matched exactly.

- In 2-3 sentences: why can't we use brute force for 50 stops?
Brute force is too slow because the number of possible stop orders grows rapidly as stops are added. With 50 stops, it would have to check 50! different routes, which becomes too inefficient very quickly.

## 8. Limitations
Two limitations of your app or of the simulated data.
1.) Our simulated data has only 21 orders, so it doesn’t show how the app performs with hundreds of orders. Also, none of the orders share a deadline, so the sample doesn’t demonstrate how the queue uses delivery value to break deadline ties.

2.) The limitation of the application is its performance depends heavily on the size of the capacity, the dp_select() algorithm uses a dynamic programming table to calculate the maximum value that can be obtained while staying within a given capacity. As the capacity increases, the algorithm must create a larger table and perform more calculations for every item.

## 9. Contributions
Each student writes 2-3 sentences on what they built and tested.

Benjamin Quinones: I completed and tested Student A’s assigned algorithms: build_index, merge_sort, lower_bound, the MinHeap, and kmp_search. For the shared route-planning part, I implemented the nearest-neighbor and 2-opt heuristic and compared it with brute force. I also completed my Big-O table entries and ran the merge-sort doubling test.

Mary Jonn Justiniano: I completed and tested Student B's assigned algorithms: greedy algorithm, dynamic programming, and graph algorithms that include breadth-first search, dijkstra and kruskal algorithm. I implemented the brute force algorithm in part 8 that evaluates every possible arrangement of the given stops to find the shortest possible tour. The algorithm uses the permutations function to generate all possible stop arrangements. I tested and ran the dp_select doubling test to determine that the capacity may be staying constant while the number of items double.
