from os import listdir
from _heapq import heappush, heappop
from _json import make_scanner


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    strict = True
    memo = {}

    def parse_constant(self, _x):
        return 0


_scan = make_scanner(_Ctx())
_table = str.maketrans(" \n", ",,")


def solve(text):
    # Input is plain decimal integers separated by one space, LF-ended
    # lines. Turning separators into commas makes it a JSON array, which
    # the C scanner parses far faster than splitting and map(int, ...).
    a = _scan("[" + text.translate(_table)[:-1] + "]", 0)[0]
    lines = []
    append = lines.append
    i = 1
    for _ in range(a[0]):
        n, m, s = a[i], a[i + 1], a[i + 2]
        i += 3
        hubs = a[i:i + s]
        i += s
        if m == 0:
            append(f"{s} 0")
            continue
        if s == n:
            append(f"{n} 0")
            i += 3 * m
            continue
        adj = [[] for _ in range(n)]
        it = iter(a[i:i + 3 * m])
        i += 3 * m
        for u in it:
            v = next(it)
            # Pack (weight, target): n <= 5000 < 8192, so 13 bits hold v.
            adj[u].append((next(it) << 13) | v)
        dist = [1 << 62] * n
        pq = list(hubs)
        for h in hubs:
            dist[h] = 0
        pq.sort()
        cnt = 0
        tot = 0
        push = heappush
        pop = heappop
        while pq:
            x = pop(pq)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            cnt += 1
            tot += d
            if cnt == n:
                break
            for e in adj[u]:
                v = e & 8191
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(pq, (nd << 13) | v)
        append(f"{cnt} {tot}")
    return "\n".join(lines) + "\n"


for _name in listdir("/input"):
    if _name.endswith(".in"):
        with open("/input/" + _name) as _f:
            _out = solve(_f.read())
        with open("/output/" + _name[:-3] + ".out", "w") as _f:
            _f.write(_out)
