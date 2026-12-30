"""Binary search and streaming Top-K selection (`heapq`) for ML ranking and calibration."""

import heapq
from collections.abc import Iterable, Sequence


def binary_search_threshold(sorted_scores: Sequence[float], threshold: float) -> int:
    """Return the first index in an ascending sequence with value >= threshold.

    Application: Fast O(log n) lookup of operating points on sorted model
    confidence scores (e.g., selecting the smallest index meeting a target
    precision/recall cutoff).

    Time complexity: O(log n). Space complexity: O(1).
    """
    low, high = 0, len(sorted_scores)
    while low < high:
        mid = (low + high) // 2
        if sorted_scores[mid] < threshold:
            low = mid + 1
        else:
            high = mid
    return low


def top_k_heap(
    scored_items: Iterable[tuple[float, int]], k: int
) -> list[tuple[float, int]]:
    """Select the k highest-scoring (score, item_id) pairs using a bounded min-heap.

    Application: Selecting top-k candidate passages during RAG retrieval or
    top-k candidate boxes prior to Non-Maximum Suppression without sorting the
    entire candidate stream.

    Time complexity: O(n log k). Space complexity: O(k).
    Tie-breaking: Higher score first; lower item_id wins ties deterministically.
    """
    if k <= 0:
        return []
    # Store (score, -item_id) so ties favor smaller item_id when popping the minimum.
    heap: list[tuple[float, int]] = []
    for score, item_id in scored_items:
        entry = (score, -item_id)
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif entry > heap[0]:
            heapq.heapreplace(heap, entry)
    return [(score, -neg_id) for score, neg_id in sorted(heap, reverse=True)]


def top_k_sort(
    scored_items: Iterable[tuple[float, int]], k: int
) -> list[tuple[float, int]]:
    """Reference O(n log n) full-sort baseline for Top-K comparison."""
    if k <= 0:
        return []
    ordered = sorted(scored_items, key=lambda pair: (-pair[0], pair[1]))
    return ordered[:k]
