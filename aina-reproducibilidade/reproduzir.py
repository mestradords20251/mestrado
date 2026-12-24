"""Python 3.9+ sem dependências. Confere os arquivos e recalcula indicadores selecionados."""
from pathlib import Path
from collections import Counter
from itertools import product
from statistics import median,mean
import csv,hashlib,json
p=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok:raise SystemExit(msg)
def read(name):
    with (p/name).open(encoding='utf8') as f:return list(csv.DictReader(f))
if (p/'SHA256SUMS').exists():
    for line in (p/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        check(hashlib.sha256((p/n).read_bytes()).hexdigest()==h,'Divergência em '+n)
r=read('v6r1/metricas.csv')
a=json.loads((p/'v6r1/analise.json').read_text())
arms=['A_IPV4','B_IPV6','C_DUAL']
vectors=['ECHO','FRAGMENT','SOURCE_VALIDATION']
check(Counter((int(x['block']),x['arm'],x['vector']) for x in r if x['phase']=='formal')==Counter(product(range(1,113),arms,vectors)) and len(r)==1008,'Matriz V6R1 inválida')
print('V6R1 | 112 blocos | 1008 execuções')
print('Vetor,arquitetura,incidentes,aceites,mediana_detecção_s,mediana_reação_s,mediana_p95_ms')
for v,g in product(vectors,arms):
    b=[x for x in r if x['arm']==g and x['vector']==v]
    def med(k,scale=1):
        xs=[float(x[k])*scale for x in b if x[k]]
        return median(xs) if xs else None
    inc=sum(int(x['incident']) for x in b)
    acc=sum(int(x['radius_accepted']) for x in b)
    ref=a['vectors'][v]['arms'][g]
    check((inc,acc)==(ref['incidents'],ref['auth_accepted']),v+g)
    check(med('detection_s')==ref['detection']['median_s'],v+g+' detecção')
    print(v,g,inc,acc,med('detection_s'),med('reaction_from_load_s'),med('radius_load_accepted_p95_s',1000),sep=',')
ids=set((p/'historico/execucoes.txt').read_text().splitlines())
initial=set((p/'historico/iniciais30.txt').read_text().splitlines())
d=read('historico/desempenho.csv')
s=read('historico/sondas.csv')
t=read('historico/tempos.csv')
check(len(initial)==30 and initial<ids and len(ids)==120 and len(d)==160 and len(t)==80 and len(s)==5414,'Histórico incompleto')
check(all(x['execucao'] in ids for x in d+s+t),'Identificador inválido')
print('Histórico | 120 execuções, incluindo 30 iniciais | 5414 sondas')
for g in ('V4','V6','DUAL'):
    times={}
    for x in t:
        i=x['execucao']
        if i.startswith(g+'_'):times[i]=max(times.get(i,0),float(x['total_s']))
    check(len(times)==20,g)
    print(g,'tempo médio D1 (s)',mean(times.values()))
    for f,c in product(['IPv4','IPv6'],['D0','D1']):
        def keep(x):return x['execucao'].startswith(g+'_'+c+'_') and x['familia']==f
        rows=list(filter(keep,d))
        if not rows:continue
        ms=sorted(float(x['ms']) for x in s if keep(x) and x['resultado']=='ACCEPT')
        j=.95*(len(ms)-1);i=int(j)
        print(f,c,'perda (%)',mean(float(x['perda_pct']) for x in rows),'aceites',len(ms),'média e P95 (ms)',mean(ms),ms[i]+(j-i)*(ms[i+1]-ms[i]))
