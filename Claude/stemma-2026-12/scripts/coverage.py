import re,sys
from collections import defaultdict
t=open(sys.argv[1]).read(); taxa=sys.argv[2].split(',')
m=t.split('MATRIX')[1].split(';')[0]
rows={re.match(r"\s*'([^']+)'",l).group(1):l.split()[1] for l in m.strip().splitlines()}
labs=re.findall(r"^\s+\d+ '([^']+)' /", t, re.M)
cov=defaultdict(lambda: defaultdict(int)); tot=defaultdict(int)
for i,l in enumerate(labs):
    ch=l.split('.')[2]; tot[ch]+=1
    for x in taxa:
        if rows[x][i] not in '?': cov[ch][x]+=1
for ch in sorted(tot,key=lambda c:(not c.isdigit(), int(c) if c.isdigit() else 0, c)): print(ch, tot[ch], ' '.join(f'{x}:{cov[ch][x]}' for x in taxa))
