"""Shortest path via Dijkstra's algorithm, built from scratch."""

from .dijkstra import NegativeWeightError, dijkstra_shortest_paths

__version__ = "0.1.0"

__all__ = ["NegativeWeightError", "dijkstra_shortest_paths"]
