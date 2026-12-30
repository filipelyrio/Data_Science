import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from graphs_for_ml import connected_components, dfs_order, dijkstra_shortest_paths
from search_and_topk import binary_search_threshold, top_k_heap, top_k_sort


def test_binary_search_threshold_edge_cases():
    scores = [0.1, 0.25, 0.25, 0.7, 0.95]
    assert binary_search_threshold(scores, 0.0) == 0
    assert binary_search_threshold(scores, 0.25) == 1
    assert binary_search_threshold(scores, 0.8) == 4
    assert binary_search_threshold(scores, 1.0) == 5
    assert binary_search_threshold([], 0.5) == 0


def test_top_k_heap_matches_full_sort_with_ties():
    rng = random.Random(42)
    items = [(round(rng.random(), 2), idx) for idx in range(500)]
    for k in (0, 1, 5, 20, 600):
        assert top_k_heap(items, k) == top_k_sort(items, k)


def test_connected_components_groups_duplicate_clusters():
    adj = {
        "img_a": ["img_b"],
        "img_b": ["img_a", "img_c"],
        "img_c": ["img_b"],
        "img_d": [],
    }
    comps = [sorted(c) for c in connected_components(adj)]
    assert comps == [["img_a", "img_b", "img_c"], ["img_d"]]


def test_dfs_order_handles_cycles():
    adj = {"A": ["B", "C"], "B": ["D", "A"], "C": ["D"], "D": []}
    assert dfs_order(adj, "A") == ["A", "B", "D", "C"]
    assert dfs_order(adj, "MISSING") == []


def test_dijkstra_shortest_paths():
    graph = {
        "input": [("raw", 1.0), ("clahe", 4.0)],
        "raw": [("cnn", 2.0), ("yolo", 8.0)],
        "clahe": [("yolo", 1.5)],
        "cnn": [("api", 1.0)],
        "yolo": [("api", 0.5)],
        "api": [],
    }
    dists = dijkstra_shortest_paths(graph, "input")
    assert dists["api"] == pytest.approx(4.0)
    assert dists["yolo"] == pytest.approx(5.5)

    with pytest.raises(ValueError, match="non-negative"):
        dijkstra_shortest_paths({"a": [("b", -1.0)], "b": []}, "a")
