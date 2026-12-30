"""Graph algorithms (BFS, DFS, connected components, Dijkstra) applied to ML pipelines."""

import heapq
from collections import deque
from collections.abc import Hashable, Iterable, Mapping, Sequence


def connected_components[T: Hashable](
    adjacency: Mapping[T, Iterable[T]],
) -> list[list[T]]:
    """Find undirected connected components using BFS.

    Application: Grouping near-duplicate images (e.g., Hamming distance <= t
    over perceptual dHash values) so duplicate clusters stay inside the same
    train/val/test split and prevent data leakage.

    Time complexity: O(V + E). Space complexity: O(V).
    """
    visited: set[T] = set()
    components: list[list[T]] = []
    for node in adjacency:
        if node in visited:
            continue
        queue: deque[T] = deque([node])
        visited.add(node)
        group: list[T] = []
        while queue:
            current = queue.popleft()
            group.append(current)
            for neighbor in adjacency.get(current, ()):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(group)
    return components


def dfs_order[T: Hashable](adjacency: Mapping[T, Sequence[T]], start: T) -> list[T]:
    """Iterative depth-first traversal avoiding recursion limits on deep graphs.

    Time complexity: O(V + E). Space complexity: O(V).
    """
    if start not in adjacency:
        return []
    visited: set[T] = set()
    stack: list[T] = [start]
    order: list[T] = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in reversed(adjacency.get(node, ())):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def dijkstra_shortest_paths[T: Hashable](
    graph: Mapping[T, Sequence[tuple[T, float]]], source: T
) -> dict[T, float]:
    """Compute minimum non-negative path costs from `source` using a binary min-heap.

    Application: Selecting minimum-latency or minimum-cost multi-stage inference
    execution paths across candidate model/preprocessing DAGs.

    Time complexity: O((V + E) log V). Space complexity: O(V).
    """
    distances: dict[T, float] = {source: 0.0}
    heap: list[tuple[float, int, T]] = [(0.0, 0, source)]
    counter = 1
    while heap:
        dist, _, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue
        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            candidate = dist + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, counter, neighbor))
                counter += 1
    return distances
