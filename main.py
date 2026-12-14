"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in the input directory and writes the total
weight of a minimum spanning tree (or -1 when disconnected) to the
matching file in the output directory.

Algorithm: Kruskal. All integers are parsed in one C-speed pass with
map(int, bytes.split()); edges are ordered by sorting indices with the
weight list's __getitem__ as key, which avoids building a tuple per
edge; union-find uses path halving and union by size, and the scan
stops as soon as n - 1 edges have been taken.
"""

import os


def solve(data):
    # Header first: n == 1 is connected with answer 0, and fewer than
    # n - 1 edges can never connect the graph.
    head = data.split(b"\n", 1)[0].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    ints = list(map(int, data.split()))
    us = ints[2::3]
    vs = ints[3::3]
    ws = ints[4::3]
    order = sorted(range(m), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    # Local aliases: the scan below is the hot loop, so keep every
    # list it touches in a local variable.
    par = parent
    siz = size
    for i in order:
        ru = us[i]
        rv = vs[i]
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if siz[ru] < siz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            siz[ru] += siz[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    if name.endswith(".in"):
        name = name[:-3] + ".out"
    else:
        name = name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
