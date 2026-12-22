import random

import pytest

from shortest_path_dijkstra import NegativeWeightError, dijkstra_shortest_paths


def _brute_force_bellman_ford(graph, source, nodes):
    distances = {node: float("inf") for node in nodes}
    distances[source] = 0

    for _ in range(len(nodes)):
        updated = False
        for u in graph:
            for v, weight in graph[u]:
                if distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    updated = True
        if not updated:
            break

    return {node: dist for node, dist in distances.items() if dist != float("inf")}


class TestDijkstraShortestPaths:
    def test_a_classic_four_node_graph(self):
        graph = {
            "A": [("B", 4), ("C", 1)],
            "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)],
            "D": [],
        }
        assert dijkstra_shortest_paths(graph, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}

    def test_an_unreachable_node_is_absent_from_the_result(self):
        graph = {"A": [("B", 1)], "B": [], "C": []}
        assert dijkstra_shortest_paths(graph, "A") == {"A": 0, "B": 1}

    def test_the_source_with_no_edges_at_all(self):
        assert dijkstra_shortest_paths({"A": []}, "A") == {"A": 0}

    def test_a_negative_edge_weight_raises(self):
        with pytest.raises(NegativeWeightError):
            dijkstra_shortest_paths({"A": [("B", -1)], "B": []}, "A")

    def test_multiple_paths_to_the_same_node_pick_the_shortest(self):
        graph = {
            "A": [("B", 10), ("C", 1)],
            "B": [],
            "C": [("B", 1)],
        }
        assert dijkstra_shortest_paths(graph, "A") == {"A": 0, "B": 2, "C": 1}


class TestRandomStressAgainstBellmanFord:
    def test_many_random_graphs_match_an_independent_bellman_ford_reference(self):
        """The core correctness property: Dijkstra's heap-based
        approach must match an independent Bellman-Ford reference
        (which relaxes every edge repeatedly until no further
        improvement is found), across many random non-negative-
        weight graphs."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(1, 6)
            nodes = [f"n{i}" for i in range(n)]
            graph = {node: [] for node in nodes}
            for _ in range(rng.randint(0, n * 2)):
                u, v = rng.choice(nodes), rng.choice(nodes)
                if u != v:
                    weight = rng.randint(0, 10)
                    graph[u].append((v, weight))

            source = rng.choice(nodes)
            assert dijkstra_shortest_paths(graph, source) == _brute_force_bellman_ford(
                graph, source, nodes
            )
