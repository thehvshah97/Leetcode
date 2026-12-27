# Leetcode

## About
A collection of Python solutions to LeetCode and coding interview problems, organized by algorithmic topic. Many problems include multiple implementations—such as recursion, memoization, tabulation, and space-optimized approaches—to compare time and space complexity trade-offs.

All solutions use the **Python 3.11+ standard library** with zero runtime third-party dependencies.

## Repository Structure

```text
solutions/   # 121 solution modules grouped by topic (snake_case)
tests/       # unittest / pytest suite (import checks + core solution tests)
pyproject.toml
.github/workflows/ci.yml
```

### Topics Covered

| Topic | Files |
| --- | ---: |
| `solutions/dynamic_programming/` | 41 |
| `solutions/arrays/` | 18 |
| `solutions/strings/` | 10 |
| `solutions/binary_search/` | 8 |
| `solutions/greedy/` | 6 |
| `solutions/math/` | 5 |
| `solutions/recursion/` | 4 |
| `solutions/sorting/` | 4 |
| `solutions/stack/` | 4 |
| `solutions/bit_manipulation/` | 3 |
| `solutions/hash_map/` | 3 |
| `solutions/heaps/` | 3 |
| `solutions/matrix/` | 3 |
| `solutions/trees/` | 3 |
| `solutions/graphs/` | 2 |
| `solutions/backtracking/` | 1 |
| `solutions/design/` | 1 |
| `solutions/intervals/` | 1 |
| `solutions/misc/` | 1 |

## Running Tests & Checks

No extra packages are required to run the test suite:

```bash
python3 -m compileall -q solutions tests
python3 -m unittest discover -s tests -v
```

If you install optional dev tools (`pip install -e ".[dev]"`):

```bash
pytest
ruff check solutions tests
```

## Contributing a New Solution
1. Add a `snake_case` module under `solutions/<topic>/` with a short module docstring noting the topic and approaches.
2. Add `@staticmethod` to helper/solution methods that do not use `self`.
3. Add matching assertions in `tests/` and run the test suite before pushing.
