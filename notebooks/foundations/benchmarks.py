"""Empirical Big-O scaling benchmark for Top-K heap vs. full sort and binary vs. linear search."""

import random
from time import perf_counter

from search_and_topk import binary_search_threshold, top_k_heap, top_k_sort


def run_benchmarks(seed: int = 42) -> list[dict[str, float | int]]:
    rng = random.Random(seed)
    rows: list[dict[str, float | int]] = []
    for n in (1_000, 10_000, 100_000):
        scored = [(rng.random(), idx) for idx in range(n)]
        k = 10

        t0 = perf_counter()
        heap_out = top_k_heap(scored, k)
        heap_ms = (perf_counter() - t0) * 1000.0

        t0 = perf_counter()
        sort_out = top_k_sort(scored, k)
        sort_ms = (perf_counter() - t0) * 1000.0
        assert heap_out == sort_out

        sorted_scores = sorted(score for score, _ in scored)
        cutoff = 0.95
        t0 = perf_counter()
        bin_idx = binary_search_threshold(sorted_scores, cutoff)
        bin_us = (perf_counter() - t0) * 1e6

        t0 = perf_counter()
        lin_idx = next((i for i, val in enumerate(sorted_scores) if val >= cutoff), n)
        lin_us = (perf_counter() - t0) * 1e6
        assert bin_idx == lin_idx

        rows.append(
            {
                "n": n,
                "k": k,
                "top_k_heap_ms": round(heap_ms, 3),
                "top_k_sort_ms": round(sort_ms, 3),
                "binary_search_us": round(bin_us, 2),
                "linear_scan_us": round(lin_us, 2),
            }
        )
    return rows


if __name__ == "__main__":
    print(
        "| n | k | Heap Top-K (ms) | Full Sort (ms) | Binary Search (us) | Linear Scan (us) |"
    )
    print("| ---: | ---: | ---: | ---: | ---: | ---: |")
    for row in run_benchmarks():
        print(
            f"| {row['n']:,} | {row['k']} | {row['top_k_heap_ms']:.3f} | "
            f"{row['top_k_sort_ms']:.3f} | {row['binary_search_us']:.2f} | "
            f"{row['linear_scan_us']:.2f} |"
        )
