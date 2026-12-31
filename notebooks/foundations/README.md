# CS & DSA Foundations Applied to Machine Learning

**Study / Research Exploration** · Core data structures, graph algorithms, and complexity analysis implemented in clean, tested Python and connected directly to applied ML workflows (retrieval ranking, duplicate-cluster splitting, and confidence calibration).

## Modules

| File | Core Algorithms | ML / AI Application | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :---: | :---: |
| [`01_cs_dsa_for_ml_walkthrough.ipynb`](01_cs_dsa_for_ml_walkthrough.ipynb) | Interactive explanatory walkthrough | Guided study notebook with runnable demos, complexity proofs, and interview self-check questions | — | — |
| [`search_and_topk.py`](search_and_topk.py) | Binary search (`bisect`-style), bounded min-heap Top-K (`heapq`) | Threshold calibration lookup; streaming Top-K retrieval & NMS pre-filtering | `O(log n)` · `O(n log k)` | `O(1)` · `O(k)` |
| [`graphs_for_ml.py`](graphs_for_ml.py) | BFS, iterative DFS, connected components, Dijkstra (`heapq`) | Perceptual-duplicate cluster grouping (leakage-free CV splits); weighted pipeline routing | `O(V + E)` · `O((V + E) log V)` | `O(V + E)` |
| [`benchmarks.py`](benchmarks.py) | Empirical scaling harness (`perf_counter`) | Verifying asymptotic crossover between `O(n log k)` heap Top-K and `O(n log n)` full sort | — | — |
| [`test_foundations.py`](test_foundations.py) | `pytest` correctness & edge-case suite | Deterministic verification in GitHub Actions CI | — | — |

## Run tests & empirical benchmarks

```sh
pytest notebooks/foundations -q
python notebooks/foundations/benchmarks.py
```

### Observed scaling results (Python 3.12, Linux x86-64, `seed = 42`)

| `n` | `k` | Heap Top-K `O(n log k)` (ms) | Full Sort `O(n log n)` (ms) | Binary Search `O(log n)` (µs) | Linear Scan `O(n)` (µs) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,000 | 10 | 0.125 | 0.393 | 4.79 | 31.11 |
| 10,000 | 10 | 1.086 | 5.932 | 8.25 | 329.20 |
| 100,000 | 10 | 11.473 | 75.147 | 10.43 | 3,483.50 |
