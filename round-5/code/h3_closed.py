"""Round 5, H3 (own code): the closed formula for dim H^2_{-2}(n_G) in characteristic 0 and every p >= 5
(Theorem F in H3/README.md), written with no linear algebra at all, to test against the block systems."""
import itertools

def closed_dim(n, E):
    E = [tuple(sorted(e)) for e in E]
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    leq = lambda c, b: c == b or (N[c] - {b}) <= N[b]
    down = lambda u: {x for x in range(n) if leq(x, u)}
    # edge term: N(w)-{u} in down(u) and N(u)-{w} in down(w)
    d_edge = sum(1 for u, w in E if (N[w] - {u}) <= down(u) and (N[u] - {w}) <= down(w))
    # vertex term: components of G[B_y] with no edge to N(y) - B_y,  B_y = {x in N(y): x <= y}
    d_vert = 0
    for y in range(n):
        B = {x for x in N[y] if leq(x, y)}; seen = set()
        for s in B:
            if s in seen: continue
            comp, stack = set(), [s]
            while stack:
                x = stack.pop()
                if x in comp: continue
                comp.add(x); stack += [z for z in N[x] & B if z not in comp]
            seen |= comp
            if not any(N[x] & (N[y] - B) for x in comp): d_vert += 1
    # leaf term: (c, x, y) with xy an edge, c not in {x,y}, N(c) subset of {x}
    d_leaf = sum(1 for a, b in E for x, y in ((a, b), (b, a)) for c in range(n) if c not in (x, y) and N[c] <= {x})
    # triangle term: max(0, free classes - 1)
    d_tri = 0
    for c in range(n):
        for T in itertools.combinations([v for v in range(n) if v != c], 3):
            if not N[c] <= set(T): continue
            t = list(T); present = {i for i in range(3) if t[(i + 2) % 3] in N[t[(i + 1) % 3]] and leq(c, t[i])}
            if not present: continue
            parent = {i: i for i in range(3)}
            def find(i):
                while parent[i] != i: i = parent[i]
                return i
            for i in range(3):
                a, b, d = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
                if b in N[a] and d in N[a] and c in N[a]: parent[find((i + 1) % 3)] = find((i + 2) % 3)
            dead = {find(i) for i in range(3) if i not in present}     # a class containing an absent alpha is 0
            free = {find(i) for i in present} - dead
            d_tri += max(0, len(free) - 1)
    return d_edge + d_vert + d_leaf + d_tri

def delta2_closed(n, E, u, w):
    """closed form of the edge block D(u,w) in characteristic 2 (Theorem B2 in H3/README.md)."""
    E = [tuple(sorted(e)) for e in E]
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    leq = lambda c, b: c == b or (N[c] - {b}) <= N[b]
    nb = (N[u] | N[w]) - {u, w}
    common = N[u] & N[w]
    if all(d in common and leq(d, u) and leq(d, w) for d in nb): return 1          # t free
    WA = {d for d in N[w] - N[u] - {u} if leq(d, u)}                                # W-only, below u
    UA = {d for d in N[u] - N[w] - {w} if leq(d, w)}                                # U-only, below w
    X = WA | UA; seen = set(); cnt = 0
    for s in X:
        if s in seen: continue
        comp, stack = set(), [s]
        while stack:
            x = stack.pop()
            if x in comp: continue
            comp.add(x); stack += [z for z in N[x] & X if z not in comp]
        seen |= comp
        if all((N[x] - {u, w}) <= X for x in comp): cnt += 1
    return cnt

def delta3_closed(n, E, u, w):
    """closed form of the edge block D(u,w) in characteristic 3 (Theorem B3 in H3/README.md)."""
    E = [tuple(sorted(e)) for e in E]
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    leq = lambda c, b: c == b or (N[c] - {b}) <= N[b]
    lab = {}
    for d in (N[u] | N[w]) - {u, w}:
        if d in N[u] and d in N[w]:
            lab[d] = {(True, True): 'Cb', (True, False): 'Cu', (False, True): 'Cw', (False, False): 'Cn'}[(leq(d, u), leq(d, w))]
        elif d in N[w]: lab[d] = 'WA' if leq(d, u) else 'Wbad'
        else: lab[d] = 'UA' if leq(d, w) else 'Ubad'
    t_free = not any(l in ('Wbad', 'Ubad', 'Cn') for l in lab.values())
    for a in lab:
        for b in N[a]:
            if b in lab and {lab[a], lab[b]} in ({'WA', 'Cu'}, {'UA', 'Cw'}) or (b in lab and lab[a] == lab[b] and lab[a] in ('Cu', 'Cw')):
                t_free = False
    Cb = {d for d, l in lab.items() if l == 'Cb'}; seen = set(); unanchored_bip = 0
    for s in Cb:
        if s in seen: continue
        col, stack, bip = {s: 1}, [s], True
        while stack:
            x = stack.pop()
            for z in N[x] & Cb:
                if z not in col: col[z] = -col[x]; stack.append(z)
                elif col[z] == col[x]: bip = False
        seen |= set(col)
        anchors = set()
        for a in col:
            for z in N[a]:
                if lab.get(z) == 'Cu': anchors.add((a, 1))
                if lab.get(z) in ('Cw', 'Cn'): anchors.add((a, -1))
        if not anchors:
            if bip: unanchored_bip += 1
        elif not bip or len({col[a] * c for a, c in anchors}) > 1:
            t_free = False
    return (1 if t_free else 0) + unanchored_bip
