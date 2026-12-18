import sys, itertools, random, re
def read(fn):
    t=open(fn,encoding='utf8').read()
    m=t.split('MATRIX')[1].split(';')[0]
    rows={}
    for line in m.strip().splitlines():
        mm=re.match(r"\s*'([^']+)'\s+(\S+)",line); rows[mm.group(1)]=mm.group(2)
    return rows
def dist(rows,a,b,cols):
    d=n=0
    for i in cols:
        x,y=rows[a][i],rows[b][i]
        if x in '?-' or y in '?-': continue
        n+=1; d+= x!=y
    return (d/n if n else float('nan')), d, n
def nj(taxa,D):
    nodes=list(taxa); D={(a,b):D[(a,b)] for a in taxa for b in taxa}
    edges=[]; k=0
    while len(nodes)>3:
        r=len(nodes); R={i:sum(D[(i,j)] for j in nodes) for i in nodes}
        best=min(((r-2)*D[(i,j)]-R[i]-R[j],i,j) for i,j in itertools.combinations(nodes,2))
        _,i,j=best; k+=1; u=f'#{k}'
        li=D[(i,j)]/2+(R[i]-R[j])/(2*(r-2)); lj=D[(i,j)]-li
        edges+= [(u,i,li),(u,j,lj)]
        for m in nodes:
            if m in (i,j): continue
            D[(u,m)]=D[(m,u)]=(D[(i,m)]+D[(j,m)]-D[(i,j)])/2
        D[(u,u)]=0
        nodes=[m for m in nodes if m not in (i,j)]+[u]
    a,b,c=nodes; c0='#c'
    la=(D[(a,b)]+D[(a,c)]-D[(b,c)])/2; lb=D[(a,b)]-la; lc=D[(a,c)]-la
    edges+=[(c0,a,la),(c0,b,lb),(c0,c,lc)]
    return edges
fn=sys.argv[1]; taxa=sys.argv[2].split(',')
rows=read(fn); N=len(next(iter(rows.values())))
cols=range(N)
D={}
print(fn, 'chars',N)
for a,b in itertools.product(taxa,taxa):
    p,d,n=dist(rows,a,b,cols); D[(a,b)]=p
    if a<b: print(f'  {a}-{b}: p={p:.4f}  ({d}/{n})')
E=nj(taxa,D)
for e in E: print('  edge',e[0],e[1],round(e[2],4))
# agreement patterns among taxa where all present & non-gap & variant
from collections import Counter
pat=Counter()
for i in cols:
    s=[rows[t][i] for t in taxa]
    if any(x in '?-' for x in s): continue
    if len(set(s))==1: continue
    # pattern label
    groups={}
    for t,x in zip(taxa,s): groups.setdefault(x,[]).append(t)
    pat['|'.join(sorted(''.join(g) for g in groups.values()))]+=1
for k,v in pat.most_common(): print('  pattern',k,v)
# bootstrap topology for 4 taxa
if len(taxa)==4:
    random.seed(1); top=Counter(); cl=list(cols)
    for _ in range(1000):
        sm=[random.choice(cl) for _ in cl]
        Db={(a,b):dist(rows,a,b,sm)[0] for a in taxa for b in taxa}
        e=nj(taxa,Db); pairs=[tuple(sorted(x[1] for x in e if x[0]==u)) for u in {x[0] for x in e if x[0]!='#c'}]
        top[str(pairs)]+=1
    print('  bootstrap',top)
