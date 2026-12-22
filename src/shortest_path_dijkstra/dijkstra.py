"""Finding the shortest path distances from a single source node
to every other node in a weighted graph with non-negative edge
weights, built from scratch via Dijkstra's algorithm - a min-heap
of (distance, node) pairs always explores the currently-closest
unfinalized node next, which is what guarantees that a node's
distance is correct the moment it is first popped off the heap."""

from __future__ import annotations

import heapq

__all__ = ["dijkstra_shortest_paths", "NegativeWeightError"]


class NegativeWeightError(ValueError):
    """Raised when the graph contains a negative edge weight,
    which Dijkstra's algorithm cannot handle correctly."""


def dijkstra_shortest_paths(
    graph: dict[str, list[tuple[str, float]]], source: str
) -> dict[str, float]:
    """Returns a dictionary mapping every node reachable from
    `source` to its shortest-path distance from `source`, given
    `graph` as an adjacency list: `graph[node]` is a list of
    `(neighbor, weight)` pairs for every edge leaving `node`.
    A node unreachable from `source` is simply absent from the
    returned dictionary.

    A min-heap always pops the unfinalized node with the smallest
    tentative distance found so far. Once a node is popped, its
    distance is final and can never be improved upon later -
    since every edge weight is non-negative, any other path to
    that node that went through a not-yet-explored node would
    necessarily already be at least as long as the direct
    distance already found, as the heap always explores strictly
    non-decreasing distances. For each of the popped node's
    neighbors, a prospective "relaxed" distance through the popped
    node is computed; if it improves on anything recorded for that
    neighbor so far (or nothing has been recorded yet), the
    neighbor's distance is updated and pushed onto the heap, to be
    considered as a candidate "closest unfinalized node" in a
    future iteration. Stale heap entries - for a node whose
    distance was already finalized through a better path found
    later - are simply skipped when popped, rather than removed
    from the heap directly, since removing an arbitrary entry
    from a heap is not efficient.
    """
    for node, edges in graph.items():
        for _, weight in edges:
            if weight < 0:
                raise NegativeWeightError(
                    f"negative edge weight found in edges from {node!r}"
                )

    distances: dict[str, float] = {source: 0}
    finalized: set[str] = set()
    heap: list[tuple[float, str]] = [(0, source)]

    while heap:
        current_distance, node = heapq.heappop(heap)

        if node in finalized:
            continue
        finalized.add(node)

        for neighbor, weight in graph.get(node, []):
            candidate_distance = current_distance + weight
            if neighbor not in distances or candidate_distance < distances[neighbor]:
                distances[neighbor] = candidate_distance
                heapq.heappush(heap, (candidate_distance, neighbor))

    return distances
