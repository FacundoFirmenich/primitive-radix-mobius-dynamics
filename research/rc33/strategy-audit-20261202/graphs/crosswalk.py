"""Match independent survivors with the archived complete-form catalogue."""
import ast,csv,itertools,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
PERMS=list(itertools.permutations(range(5)))
def canonical(t,s,strict,swap=False):
    keys=[]
    for p in PERMS:
        a=[0]*5;b=[0]*5
        for i in range(5):a[p[i]]=p[t[i]];b[p[i]]=p[s[i]]
        st=tuple(sorted((l,p[i],f) for l,i,f in strict))
        keys.append((tuple(a),tuple(b),st))
        if swap:keys.append((tuple(b),tuple(a),tuple(sorted((1-l,i,f) for l,i,f in st))))
    return min(keys)
text=(HERE/'ROUND015_CLASS_TO_NORMAL_FORM.csv').read_text();text=text[text.index('index,canonical_key,'):]
archive={}
for row in csv.DictReader(text.splitlines()):
    t,s,g,i,f=ast.literal_eval(row['canonical_key'])
    archive[canonical(t,s,[(g,i,f)],True)]=row['normal_form']
two={}
for row in csv.DictReader((HERE/'ARITHMETIC_EXCLUSIONS_6.csv').read_text().splitlines()):
    t=list(map(int,row['T'].split(',')));s=list(map(int,row['S'].split(',')))
    st=[]
    for e in row['strict_edges'].split('|'):
        source,factor=e[1:].split(':r');st.append(('TS'.index(e[0]),int(source),int(factor)))
    two[canonical(t,s,st,True)]=row['id']
result=[]
for row in json.loads((HERE/'high_cone_survivors.json').read_text()):
    st=[('TS'.index(e['letter']),e['source'],e['factor']) for e in row['strict']]
    key=canonical(row['t'],row['s'],st,True)
    reference=archive.get(key) if len(st)==1 else two.get(key)
    assert reference is not None,('Uncovered independent survivor',row)
    result.append(dict(t=row['t'],s=row['s'],strict=row['strict'],reference=reference))
covered=set(r['reference'] for r in result if len(r['strict'])==1)
print('Independent single-strict survivors:',sum(len(r['strict'])==1 for r in result))
print('Covered archived forms:',len(covered))
print('Archived forms eliminated earlier:',sorted(set(archive.values())-covered))
print('Independent two-strict survivors:',sum(len(r['strict'])==2 for r in result))
print('All covered by symbolic terminal exclusions (up to color exchange).')
(HERE/'independent_catalogue_crosswalk.json').write_text(json.dumps(result,indent=2)+'\n')
