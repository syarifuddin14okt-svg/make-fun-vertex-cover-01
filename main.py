import os

def solve_one(n, adj):
    # Minimum vertex cover = n - (maximum independent set), and a maximum
    # independent set of G is a maximum clique of the complement graph.
    # Solve that with Tomita-style MCS branch and bound: greedy colouring
    # of the candidate set gives an upper bound per vertex, candidates are
    # kept as bitmasks so colouring/intersection are single int operations.
    if n == 1:
        return 0
    full = (1 << n) - 1
    comp = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    # Reorder: highest complement degree first (best colouring bounds).
    order = [v for _, v in sorted((-comp[v].bit_count(), v) for v in range(n))]
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    cadj = [0] * n
    for i, v in enumerate(order):
        m = comp[v]; nm = 0
        while m:
            lsb = m & -m; m ^= lsb
            nm |= 1 << pos[lsb.bit_length() - 1]
        cadj[i] = nm
    # Greedy clique lower bound in degree order.
    cand = full; best = 0
    while cand:
        lsb = cand & -cand; v = lsb.bit_length() - 1
        best += 1; cand &= cadj[v]

    def expand(rsize, p):
        nonlocal best
        # Greedy colouring of the candidate set, bitmask colour classes:
        # vertices sharing a colour are pairwise non-adjacent in the
        # complement, so rsize + colour bounds any clique through them.
        ordered = []; colours = []; colour = 0; q = p
        while q:
            colour += 1
            avail = q
            while avail:
                lsb = avail & -avail; v = lsb.bit_length() - 1
                ordered.append(v); colours.append(colour)
                q ^= lsb; avail ^= lsb; avail &= ~cadj[v]
        for i in range(len(ordered) - 1, -1, -1):
            if rsize + colours[i] <= best:
                return
            v = ordered[i]
            new_p = p & cadj[v]
            if new_p:
                expand(rsize + 1, new_p)
            elif rsize + 1 > best:
                best = rsize + 1
            p &= ~(1 << v)

    expand(0, full)
    return n - best

def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    # map(int, ...) over the split tokens is the fastest stdlib parse;
    # index into the flat list instead of driving an iterator per number.
    data = list(map(int, open(os.path.join(inp, name), "rb").read().split()))
    t = data[0]; idx = 1
    ans = []
    for _ in range(t):
        n = data[idx]; m = data[idx + 1]; idx += 2
        adj = [0] * n
        for _ in range(m):
            u = data[idx]; v = data[idx + 1]; idx += 2
            adj[u] |= 1 << v; adj[v] |= 1 << u
        ans.append(str(solve_one(n, adj)))
    os.makedirs(out, exist_ok=True)
    base = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out, base + ".out"), "w") as f:
        f.write("\n".join(ans) + "\n")

if __name__ == "__main__":
    main()
