# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/janiyabautista613/shortest-path-blitz-solver/rank.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/janiyabautista613/shortest-path-blitz-solver/reward.svg)](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast, exact single-source shortest-path solver in pure Python 3.13
(standard library only), written for the make.fun bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/competitions/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## How it works

For each query `(s, t)`, the program writes the least total weight of a
directed path from `s` to `t`, or `-1` when `t` is unreachable.

- **Dijkstra with a binary heap** (`heapq`), run once per distinct query
  source, stopping as soon as every target asked from that source is
  settled — so work is shared across all queries from the same source
  and never runs past the last needed target.
- **Exact integer arithmetic** throughout (answers can exceed 2^53, up
  to about 10^16), so no float rounding.
- **Packed edges**: each edge is one int, `(w << 15) | v`, so the hot
  relaxation loop avoids tuple unpacking.
- **Stamp array for targets** instead of a dict lookup per heap pop.
- **Touched-node reset**: the distance array is reused across sources
  with no O(N) reset per source.
- Handles parallel edges, self-loops, zero-weight edges and cycles,
  `s == t` (answer 0), and repeated queries.

## Input / output

The program reads one case from `/input/<id>.in` and writes its answers
to `/output/<id>.out` (paths may be given as command-line arguments for
local testing). Input format: first line `N M Q`, then `M` lines
`u v w` (directed edge, `0 <= w <= 10^12`), then `Q` lines `s t`.
Output: one exact integer per query, in input order, or `-1`.

## Local results

All 4 public examples pass byte-identical to the reference outputs.
Practice test (`p1-practice`, 13,003 nodes / 27,207 edges / 10,000
queries, 1.6 s cap): **~131 ms wall** including interpreter start.
Synthetic worst-case-shaped tests (road grid, zero/one/two-weight ties,
291 sources, hub fan-out, 20k-node chain with 10^11–10^12 weights,
50,000 repeated queries): **65–165 ms** each in-process.

## License

SPDX-License-Identifier: MIT — see [LICENSE](LICENSE).
