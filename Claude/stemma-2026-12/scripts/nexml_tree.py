"""Distance tree from a NEXUS character matrix (as made by the editor's File > NEXUS for SplitsTree):
uncorrected p-distance (characters missing or gapped in either witness left out, as SplitsTree does),
neighbour joining, midpoint root. Writes the NeXML block for <xenoData><stemma format="nexml">.
usage: python3 nexml_tree.py matrix.nex A,K,H "tree label" > stemma.xml"""
import sys, re, itertools
from collections import Counter
def read(fn):
    m = open(fn, encoding='utf8').read().split('MATRIX')[1].split(';')[0]
    return {re.match(r"\s*'([^']+)'", l).group(1): l.split()[1] for l in m.strip().splitlines()}
def pdist(rows, a, b):
    d = n = 0
    for x, y in zip(rows[a], rows[b]):
        if x in '?-' or y in '?-': continue
        n += 1; d += x != y
    return d / n, d, n
def nj(taxa, D):
    nodes = list(taxa); D = dict(D); edges = []; k = 0
    while len(nodes) > 3:
        r = len(nodes); R = {i: sum(D[i, j] for j in nodes if j != i) for i in nodes}
        _, i, j = min(((r - 2) * D[i, j] - R[i] - R[j], i, j) for i, j in itertools.combinations(nodes, 2))
        k += 1; u = f'u{k}'
        li = D[i, j] / 2 + (R[i] - R[j]) / (2 * (r - 2))
        edges += [(u, i, li), (u, j, D[i, j] - li)]
        for m in nodes:
            if m not in (i, j): D[u, m] = D[m, u] = (D[i, m] + D[j, m] - D[i, j]) / 2
        nodes = [m for m in nodes if m not in (i, j)] + [u]
    a, b, c = nodes; la = (D[a, b] + D[a, c] - D[b, c]) / 2
    edges += [('c', a, la), ('c', b, D[a, b] - la), ('c', c, D[a, c] - la)]
    return edges
def midpoint_root(edges, taxa):
    adj = {}
    for u, v, l in edges: adj.setdefault(u, []).append((v, l)); adj.setdefault(v, []).append((u, l))
    def paths(s):
        out = {s: (0, [s])}; st = [s]
        while st:
            x = st.pop()
            for y, l in adj[x]:
                if y not in out: out[y] = (out[x][0] + l, out[x][1] + [y]); st.append(y)
        return out
    best = max(((paths(a)[b][0], a, b) for a, b in itertools.combinations(taxa, 2)))
    L, a, b = best; path = paths(a)[b][1]; half = L / 2; acc = 0
    for x, y in zip(path, path[1:]):
        l = dict(adj[x])[y]
        if acc + l >= half: break
        acc += l
    # split edge x-y at distance half-acc from x
    t = half - acc; ed = [e for e in edges if {e[0], e[1]} != {x, y}] + [('root', x, t), ('root', y, l - t)]
    # orient from root
    adj = {}
    for u, v, l2 in ed: adj.setdefault(u, []).append((v, l2)); adj.setdefault(v, []).append((u, l2))
    out, seen, st = [], {'root'}, ['root']
    while st:
        p = st.pop()
        for q, l2 in adj[p]:
            if q not in seen: seen.add(q); out.append((p, q, l2)); st.append(q)
    return out
def nexml(taxa, oriented, label, indent='        '):
    ids = {t: f'n{i+1}' for i, t in enumerate(taxa)}
    for p, q, _ in oriented:
        for x in (p, q):
            if x not in ids: ids[x] = f'n{len(ids)+1}'
    L = [f'<nex:nexml generator="nexml_tree.py (neighbour joining on uncorrected p-distances, midpoint root)" version="0.9" xmlns:nex="http://www.nexml.org/2009" xmlns="http://www.nexml.org/2009" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">',
         '  <otus id="otus1" label="TaxaBlock">']
    L += [f'    <otu id="otu{i+1}" label="{t}"/>' for i, t in enumerate(taxa)]
    L += ['  </otus>', '  <trees otus="otus1" id="trees1" label="TreesBlock">', f'    <tree id="tree1" label="{label}" xsi:type="nex:FloatTree">']
    for x, i in ids.items():
        if x in taxa: L.append(f'      <node id="{i}" label="{x}" otu="otu{taxa.index(x)+1}"/>')
        else: L.append(f'      <node id="{i}"' + (' root="true"' if x == 'root' else '') + '/>')
    L += [f'      <edge source="{ids[p]}" target="{ids[q]}" id="e{k+1}" length="{l:.6f}"/>' for k, (p, q, l) in enumerate(oriented)]
    L += ['    </tree>', '  </trees>', '</nex:nexml>']
    return '\n'.join(indent + s for s in L)
if __name__ == '__main__':
    fn, taxa, label = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
    rows = read(fn); D = {}
    for a, b in itertools.product(taxa, taxa):
        D[a, b] = 0.0 if a == b else pdist(rows, a, b)[0]
        if a < b: print(f'{a}-{b} p={D[a,b]:.4f} {pdist(rows,a,b)[1:]}', file=sys.stderr)
    e = nj(taxa, D)
    print(nexml(taxa, midpoint_root(e, taxa), label))
