# shortest-path-dijkstra

Finding the shortest path distances from a single source node to
every other node in a weighted graph with non-negative edge
weights, built entirely from scratch via Dijkstra's algorithm.

## Decisions worth knowing

- **A min-heap of `(distance, node)` pairs always explores the
  currently-closest unfinalized node next** - this is what
  guarantees that a node's distance is correct the moment it is
  first popped off the heap, since every edge weight is non-
  negative: any other path to that node going through a not-yet-
  explored node would necessarily already be at least as long as
  the direct distance already found.
- **For each popped node's neighbors, a prospective "relaxed"
  distance through the popped node is computed and compared
  against whatever is currently recorded** - if it improves on the
  recorded distance (or nothing has been recorded yet), the
  neighbor's distance is updated and the neighbor is pushed onto
  the heap as a new candidate.
- **Stale heap entries are skipped when popped rather than removed
  directly** - a node can be pushed onto the heap multiple times
  with different tentative distances as better paths are found;
  once that node's true shortest distance is finalized (via a
  `finalized` set), any leftover heap entries for it from earlier,
  worse tentative distances are simply ignored when they
  eventually get popped, since removing an arbitrary entry from a
  heap is not efficient.
- **Negative edge weights are rejected upfront** with
  `NegativeWeightError`, since Dijkstra's core correctness argument
  (that distances only increase as the search proceeds) does not
  hold when an edge can make a path shorter after the fact.

## Usage

```python
from shortest_path_dijkstra import dijkstra_shortest_paths

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 5)],
    "D": [],
}
dijkstra_shortest_paths(graph, "A")  # {'A': 0, 'B': 3, 'C': 1, 'D': 4}
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a road-trip-distance-
planning scenario, an unreachable-node case, a negative-weight
error case, a multiple-paths-to-the-same-node case, and 150
random non-negative-weight graphs matched against an independent
Bellman-Ford reference that relaxes every edge repeatedly until no
further improvement is found.

- `test_many_random_graphs_match_an_independent_bellman_ford_reference`
  is the strongest available correctness check - confirming the
  heap-based greedy approach agrees with the slower, more general
  Bellman-Ford algorithm on every graph, across many random
  non-negative-weight graphs.

## Known limitations

- Only handles non-negative edge weights, by design; a graph that
  may contain negative weights needs Bellman-Ford instead (which
  can also detect negative cycles, something Dijkstra's algorithm
  cannot do at all).
- Only returns the shortest *distances*, not the actual shortest
  paths themselves; a caller wanting the path would need to
  additionally track, for each node, which neighbor it was reached
  through when its distance was last improved.
