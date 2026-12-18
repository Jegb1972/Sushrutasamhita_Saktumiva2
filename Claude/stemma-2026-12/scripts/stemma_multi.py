"""Distance trees from a NEXUS matrix made by the editor's nexus.mjs. Each spec: TAXA|CHAPTERS|LABEL[|ROOT]
(TAXA comma-separated; CHAPTERS comma-separated adhyāya numbers or 'all'). Only characters where every
witness of that tree is present (not '?') are used; gaps are then left out pairwise (uncorrected p).
Neighbour joining; ROOT is one witness (the tree hangs from it), or several (root in the middle of the edge that cuts them off), or absent (midpoint root); 1000 bootstrap replicates for the topology. Writes NeXML to stdout,
a report to stderr.  usage: python3 stemma_multi.py matrix.nex 'A,K,H|all|label' ..."""
import sys, re, itertools, random
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from nexml_tree import nj, midpoint_root
def load(fn):
    t = open(fn, encoding='utf8').read()
    m = t.split('MATRIX')[1].split(';')[0]
    rows = {re.match(r"\s*'([^']+)'", l).group(1): l.split()[1] for l in m.strip().splitlines()}
    labs = re.findall(r"^\s+\d+ '([^']+)' /", t, re.M)
    return rows, [l.split('.')[2] for l in labs]
def p(rows, a, b, cols):
    d = n = 0
    for i in cols:
        x, y = rows[a][i], rows[b][i]
        if x == '-' or y == '-': continue
        n += 1; d += x != y
    return (d / n if n else float('nan')), d, n
def splits(edges, taxa):
    ch = {}
    for u, v, _ in edges: ch.setdefault(u, []).append(v)
    def leaves(x): return [x] if x in taxa else [l for c in ch.get(x, []) for l in leaves(c)]
    out = set()
    for u in ch:
        s = frozenset(leaves(u))
        if 1 < len(s) < len(taxa) - 1:
            out.add(min(s, frozenset(taxa) - s, key=lambda z: sorted(z)))
    return out
def fmt(s): return ''.join(sorted(s))
def outgroup_root(edges, taxa, group):
    """Root at the middle of the edge that separates `group` from the other witnesses."""
    adj = {}
    for u, v, l in edges: adj.setdefault(u, []).append((v, l)); adj.setdefault(v, []).append((u, l))
    def side(x, frm):
        if x in taxa: return {x}
        return set().union(*[side(y, x) for y, _ in adj[x] if y != frm])
    for u, v, l in edges:
        if side(v, u) == set(group) or side(u, v) == set(group):
            ed = [e for e in edges if e[:2] != (u, v)] + [('root', u, l / 2), ('root', v, l / 2)]
            a2 = {}
            for x, y, l2 in ed: a2.setdefault(x, []).append((y, l2)); a2.setdefault(y, []).append((x, l2))
            out, seen, st = [], {'root'}, ['root']
            while st:
                q = st.pop()
                for r, l2 in a2[q]:
                    if r not in seen: seen.add(r); out.append((q, r, l2)); st.append(r)
            return out
    raise SystemExit(f'no edge separates {group}')
def leaf_root(edges, leaf):
    """Root at a witness (as SplitsTree does with its first taxon): the edges point away from it."""
    adj = {}
    for u, v, l in edges: adj.setdefault(u, []).append((v, l)); adj.setdefault(v, []).append((u, l))
    out, seen, st = [], {leaf}, [leaf]
    while st:
        q = st.pop()
        for r, l in adj[q]:
            if r not in seen: seen.add(r); out.append((q, r, l)); st.append(r)
    return out
def tree(rows, chap, taxa, chapters, outgroup=None):
    cols = [i for i, c in enumerate(chap) if (chapters == 'all' or c in chapters) and all(rows[x][i] != '?' for x in taxa)]
    D = {(a, b): 0.0 if a == b else p(rows, a, b, cols)[0] for a in taxa for b in taxa}
    rep = [f'  {len(cols)} characters']
    for a, b in itertools.combinations(taxa, 2):
        q = p(rows, a, b, cols); rep.append(f'  {a}-{b}: {q[0]:.3f} ({q[1]}/{q[2]})')
    e = nj(taxa, D)
    if outgroup and len(outgroup) == 1:
        oriented = leaf_root(e, outgroup[0])
    else:
        oriented = outgroup_root(e, taxa, outgroup) if outgroup else midpoint_root(e, taxa)
    pat = Counter()
    for i in cols:
        s = [rows[x][i] for x in taxa]
        if '-' in s or len(set(s)) == 1: continue
        g = {}
        for x, y in zip(taxa, s): g.setdefault(y, []).append(x)
        pat[' | '.join(sorted(''.join(v) for v in g.values()))] += 1
    rep += [f'  pattern {k}: {v}' for k, v in pat.most_common(12)]
    if len(taxa) > 3:
        random.seed(1); obs = splits(oriented, taxa); sup = Counter()
        for _ in range(1000):
            sm = [random.choice(cols) for _ in cols]
            Db = {(a, b): 0.0 if a == b else p(rows, a, b, sm)[0] for a in taxa for b in taxa}
            for s in splits(midpoint_root(nj(taxa, Db), taxa), taxa): sup[s] += 1
        rep += [f'  split {fmt(s)}|{fmt(set(taxa)-s)}: bootstrap {sup[s]/10:.0f}%' for s in obs]
        rep += [f'  (other split {fmt(s)}|{fmt(set(taxa)-s)}: {v/10:.0f}%)' for s, v in sup.items() if s not in obs]
    return oriented, rep
if __name__ == '__main__':
    rows, chap = load(sys.argv[1])
    specs = [s.split('|') for s in sys.argv[2:]]
    alltaxa = [t for t in rows if any(t in s[0].split(',') for s in specs)]
    otu = {t: f'otu{i+1}' for i, t in enumerate(alltaxa)}
    I = '        '
    L = [f'<nex:nexml generator="stemma_multi.py (neighbour joining on uncorrected p-distances)" version="0.9" xmlns:nex="http://www.nexml.org/2009" xmlns="http://www.nexml.org/2009" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">',
         '  <otus id="otus1" label="TaxaBlock">'] + [f'    <otu id="{otu[t]}" label="{t}"/>' for t in alltaxa] + ['  </otus>',
         '  <trees otus="otus1" id="trees1" label="TreesBlock">']
    for k, (taxa, chs, label, *og) in enumerate(specs, 1):
        taxa = taxa.split(','); chs = 'all' if chs == 'all' else chs.split(',')
        oriented, rep = tree(rows, chap, taxa, chs, og[0].split(',') if og else None)
        print(f'{label}', *rep, sep='\n', file=sys.stderr)
        ids = {}
        for t in taxa: ids[t] = f't{k}n{len(ids)+1}'
        for a, b, _ in oriented:
            for x in (a, b): ids.setdefault(x, f't{k}n{len(ids)+1}')
        L.append(f'    <tree id="tree{k}" label="{label}" xsi:type="nex:FloatTree">')
        rootnode = oriented[0][0]
        for x, i in ids.items():
            r = ' root="true"' if x == rootnode else ''
            L.append(f'      <node id="{i}" label="{x}" otu="{otu[x]}"{r}/>' if x in taxa else f'      <node id="{i}"{r}/>')
        L += [f'      <edge source="{ids[a]}" target="{ids[b]}" id="t{k}e{j+1}" length="{l:.6f}"/>' for j, (a, b, l) in enumerate(oriented)]
        L.append('    </tree>')
    L += ['  </trees>', '</nex:nexml>']
    print('\n'.join(I + s for s in L))
