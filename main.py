"""Shortest Path Blitz solver.

Reads the single .in file in /input (falling back to ./input), groups the
queries by source, runs one binary-heap Dijkstra per distinct source
(stopping as soon as every target of that source is settled), caches
repeated query pairs, and writes the answers to /output/<same name>.out
(falling back to ./output).

Distances live in one array reused across sources, tagged by a per-source
stamp, so a source only pays for the nodes it actually reaches instead of
a fresh O(N) array per source.
"""

import os
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    answers = [0] * q

    if m == 0:
        # No edges: a query is 0 iff s == t, else unreachable.
        idx = 3
        for i in range(q):
            answers[i] = 0 if nums[idx] == nums[idx + 1] else -1
            idx += 2
        return "\n".join(map(str, answers)) + "\n"

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        adj[nums[idx]].append((nums[idx + 1], nums[idx + 2]))
        idx += 3

    # Group query indices by source; answer s == t and repeated pairs
    # without running a search.
    cache = {}
    by_source = {}
    for i in range(q):
        s, t = nums[idx], nums[idx + 1]
        idx += 2
        if s == t:
            answers[i] = 0
        elif (s, t) in cache:
            answers[i] = cache[(s, t)]
        else:
            lst = by_source.get(s)
            if lst is None:
                by_source[s] = [(i, t)]
            else:
                lst.append((i, t))

    dist = [0] * n
    stamp = [0] * n
    cur = 0

    for s, items in by_source.items():
        targets = set()
        for _, t in items:
            targets.add(t)
        if not adj[s]:
            # Source reaches nothing but itself (s == t already handled).
            for i, t in items:
                answers[i] = -1
                cache[(s, t)] = -1
            continue

        cur += 1
        stamp[s] = cur
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != cur:
                    stamp[v] = cur
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

        for i, t in items:
            ans = dist[t] if stamp[t] == cur else -1
            answers[i] = ans
            cache[(s, t)] = ans

    return "\n".join(map(str, answers)) + "\n"


def main():
    if os.path.isdir("/input"):
        in_dir, out_dir = "/input", "/output"
    else:
        in_dir, out_dir = "input", "output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
