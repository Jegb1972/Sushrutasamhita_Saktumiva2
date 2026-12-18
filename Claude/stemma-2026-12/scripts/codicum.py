"""Insert a stemma codicum (a hypothesis drawn by hand from the distance trees, no branch lengths) as the
first tree of the <stemma> in an edition file. Usage: python3 codicum.py file.xml 'NEWICK' 'label'
NEWICK: nested parentheses with node names after the closing parenthesis, e.g. ((A)β,(K,H)ν)α ;
witnesses must already be <otu>s of the stemma's NeXML."""
import sys, re
def parse(s):
    s = s.strip().rstrip(';'); i = 0
    def node():
        nonlocal i
        kids = []
        if s[i] == '(':
            i += 1
            while True:
                kids.append(node())
                if s[i] == ',': i += 1; continue
                if s[i] == ')': i += 1; break
        m = re.match(r'[^,()]*', s[i:]); name = m.group(0).strip(); i += m.end()
        return {'name': name, 'kids': kids}
    return node()
path, nw, label = sys.argv[1:4]
t = open(path, encoding='utf8').read()
otu = dict((l, i) for i, l in re.findall(r'<otu id="([^"]+)" label="([^"]+)"/>', t.split('</otus>')[0]))
tree = parse(nw); nodes, edges = [], []
def walk(n, parent=None):
    nid = f'c{len(nodes)+1}'
    attrs = f' label="{n["name"]}"' if n['name'] else ''
    if not n['kids']:
        if n['name'] not in otu: raise SystemExit(f'{n["name"]} is not an otu in {path}')
        attrs += f' otu="{otu[n["name"]]}"'
    if parent is None: attrs += ' root="true"'
    nodes.append(f'      <node id="{nid}"{attrs}/>')
    if parent: edges.append(f'      <edge source="{parent}" target="{nid}" id="c{parent[1:]}-{nid[1:]}"/>')
    for k in n['kids']: walk(k, nid)
walk(tree)
ind = '        '
block = [f'    <tree id="codicum" label="{label}" xsi:type="nex:IntTree">'] + nodes + edges + ['    </tree>']
block = '\n'.join(ind + l for l in block) + '\n'
assert t.count('<trees otus="otus1" id="trees1" label="TreesBlock">') == 1 and 'id="codicum"' not in t
t = re.sub(r'(<trees otus="otus1" id="trees1" label="TreesBlock">\n)', lambda m: m.group(1) + block, t, count=1)
open(path, 'w', encoding='utf8').write(t)
