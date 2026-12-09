"""Shortest Path Blitz — fast exact single-source shortest paths.

Reads one case from /input/<id>.in (or argv[1]) and writes one answer
per query to /output/<id>.out (or argv[2]).

Method: Dijkstra with a binary heap (heapq), run once per distinct query
source, stopping as soon as every target asked from that source is
settled. Distances are exact Python ints (answers can pass 2**53), and
the distance array is reused across sources via a touched-node list so
no O(N) reset is paid per source. Edges are stored packed into one int
per edge, (w << 15) | v (N <= 25000 < 2**15), so the hot loop avoids
tuple unpacking; targets are marked in a stamp array instead of a
dict lookup per heap pop. Only the standard library is used.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16
VMASK = 32767  # N <= 25000 < 2**15, so 15 bits hold any node id


def solve(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    n = nums[p]
    m = nums[p + 1]
    q = nums[p + 2]
    p += 3

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((w << 15) | v)

    # Group queries by source: source -> {target: [query indices]}
    by_src = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        tgts = by_src.get(s)
        if tgts is None:
            by_src[s] = {t: [i]}
        else:
            lst = tgts.get(t)
            if lst is None:
                tgts[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    dist = [INF] * n
    want = [0] * n  # stamp array: want[t] == mark means t is a target of this source
    mark = 0

    for s, tgts in by_src.items():
        mark += 1
        for t in tgts:
            want[t] = mark
        remaining = len(tgts)
        dist[s] = 0
        heap = [(0, s)]
        touched = [s]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if want[u] == mark:
                for i in tgts[u]:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for code in adj[u]:
                nd = d + (code >> 15)
                v = code & VMASK
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for u in touched:
            dist[u] = INF

    with open(out_path, "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        name = os.listdir("/input")[0]
        in_path = "/input/" + name
        out_path = "/output/" + name
        os.makedirs("/output", exist_ok=True)
    solve(in_path, out_path)


if __name__ == "__main__":
    main()
