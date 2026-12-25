"""Valida o grafo exportado, sem extrair imagens ou iniciar nós."""
from pathlib import Path
import csv,sys,zipfile,json,hashlib,collections
base=Path(__file__).resolve().parent/'topologia'
def rows(name):
    with (base/name).open() as f:return list(csv.DictReader(f))
def check(b,s):
    if not b:raise SystemExit(s)
p=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent.parent/'projeto_mestrado_gns3.gns3project'
if zipfile.is_zipfile(p):
    with zipfile.ZipFile(p) as z:
        paths=[f for f in z.infolist() if f.filename.endswith('.gns3') and f.file_size<20000000]
        check(len(paths)==1,'Escolha o project.gns3 interno correto.')
        data=z.read(paths[0])
else:data=p.read_bytes()
print('SHA-256 do JSON interno',hashlib.sha256(data).hexdigest())
t=json.loads(data)['topology']
nodes={x['node_id']:x for x in t['nodes']}
def port(x):
    n=nodes[x['node_id']];typ=n['node_type']
    return n['name'],{'ethernet_switch':'Ethernet','docker':'eth','nat':'nat'}[typ]+str(x['adapter_number'] if typ=='docker' else x['port_number'])
expected={r['id'] for r in rows('nos.csv')}
actual={n['name'] for n in nodes.values()}
check(len(nodes)==len(t['nodes'])==15 and expected==actual,'Verifique os nós '+str(actual^expected))
a=collections.Counter(tuple(sorted(port(x) for x in l['nodes'])) for l in t['links'])
b=collections.Counter(tuple(sorted((r['no_'+i],r['interface_'+i]) for i in 'ab')) for r in rows('enlaces.csv'))
check(len(t['links'])==14 and a==b,'Enlaces ausentes ou diferentes '+str(b-a))
check(not any(x.get('filters') or x.get('suspend') for x in t['links']),'Verifique filtros ou suspensão')
print('15 nós, 14 enlaces e interfaces conferidos.')
