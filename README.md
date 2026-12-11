# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/freehrdians-commits/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/freehrdians-commits/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast, exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun.

## How it works

`main.py` (Python 3.13, standard library only) reads one graph from
`/input/<id>.in` and writes the MST total weight to `/output/<id>.out`
(`-1` when the graph is not connected):

- Kruskal's algorithm: edges sorted once by weight, union-find with path
  halving and union by size.
- Fast input: the whole file is read as bytes and parsed with C-level
  `split` + `map(int, ...)`, edge triples built with slicing/`zip`.
- Exact big integers throughout (weights go up to 2^62 - 1 and the answer
  can pass 2^63), so no float or 64-bit truncation.
- Handles self-loops (ignored), duplicate edges, equal weights, `n = 1`
  (answer `0`), `m = 0`, and disconnected graphs (`-1`, including the
  `m < n - 1` fast path).
- Stops as soon as `n - 1` tree edges are taken; skips sorting entirely
  when `m == n - 1`.

## Local results

All 7 public examples pass; the practice test (17,600 vertices,
50,600 edges) solves in ~0.16 s. At the hidden-test limits
(50,000 vertices / 100,000 edges) a large sparse graph solves in ~0.30 s
and a dense 390-vertex graph in ~0.18 s on this machine, inside the
1.05–1.28 s per-test caps.

## License

MIT — see [LICENSE](LICENSE).
