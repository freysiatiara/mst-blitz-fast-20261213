from os import listdir
from json import loads
from gc import disable


def main():
    # Exact Kruskal. The rules guarantee plain decimal integers separated by
    # one space, every line ending in LF, so the bytes become one JSON integer
    # list without loss (Python integers, never floats). Edges are ordered by
    # weight through their indices, and union-find uses path halving with
    # union by size. A dense graph with a vertex on no edge is disconnected.
    disable()
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        d = f.read()
    a = loads(b"[" + d.replace(b" ", b",").replace(b"\n", b",")[:-1] + b"]")
    del d
    n = a[0]
    ans = 0
    if n > 1:
        ws = a[4::3]
        us = a[2::3]
        vs = a[3::3]
        del a
        ans = -1
        m = len(ws)
        if m >= n - 1 and (m < 2 * n or len(set(us + vs)) == n):
            order = sorted(range(m), key=ws.__getitem__)
            parent = list(range(n))
            size = [1] * n
            left = n - 1
            total = 0
            for w, x, y in zip(map(ws.__getitem__, order),
                               map(us.__getitem__, order),
                               map(vs.__getitem__, order)):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                while parent[y] != y:
                    parent[y] = parent[parent[y]]
                    y = parent[y]
                if x != y:
                    if size[x] < size[y]:
                        x, y = y, x
                    parent[y] = x
                    size[x] += size[y]
                    total += w
                    left -= 1
                    if not left:
                        ans = total
                        break
    with open("/output/" + name[:-2] + "out", "w") as f:
        f.write(str(ans) + "\n")


main()
