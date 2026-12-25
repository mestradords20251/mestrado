"""Compara dados extraídos com os CSV. Não executa código das evidências."""
import hashlib, csv, json, sys, math
from pathlib import Path
p=Path(__file__).resolve().parent/'dados'
if len(sys.argv)!=2:sys.exit('Uso: python3 conferir_originais.py /caminho/runs')
root=Path(sys.argv[1]).resolve()
def check(ok,s):
    if not ok:raise SystemExit('Divergência: '+s)
def rows(f):
    with f.open(encoding='utf-8-sig') as x:return list(csv.DictReader(x))
def stream(file):
    h=hashlib.sha256()
    with file.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
files=(p/'ORIGINAIS.sha256').read_text().splitlines()
check(len(files)==3080,'quantidade de originais')
for i,line in enumerate(files):
    h,n=line.split('  ',1)
    f=root/n
    check(f.resolve()==f and root in f.parents and f.is_file() and stream(f)==h,n)
    if i%500==0:print(i,'/ 3080',flush=True)
d,t,s,c=[rows(p/(k+'.csv')) for k in ['desempenho','tempos','sondas','controle']]
def eq(a,b):return math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-10)
for r in d:
    f=root/r['execucao']/('legit_iperf_'+r['familia'][-2:]+'.json')
    a=json.loads(f.read_bytes())['end']['sum_received']
    check(eq(r['perda_pct'],a['lost_percent']) and eq(r['vazao_Mbit_s'],a['bits_per_second']/1e6) and eq(r['jitter_ms'],a['jitter_ms']),str(f))
for r in t:
    f=root/r['execucao']/'d1_timing.json'
    a=json.loads(f.read_bytes())[r['familia']]
    check(all(eq(r[k],a[v+'_seconds']) for k,v in zip(['deteccao_s','atuacao_s','total_s'],['T1_to_T2','T2_to_T3','T1_to_T3'])),str(f))
for r in c:
    i=r['execucao'];folder=root/i
    a=json.loads((folder/'timeline_validation.json').read_bytes())
    check(all(eq(r[k],a[v+'_seconds']) for k,v in zip(['referencia_s','perturbacao_s','recuperacao_s','total_s'],['T0_T1','T1_T5','T5_T6','T0_T6'])),i)
    check('FORMAL_RUN_VALID=true' in (folder/'run_validity.txt').read_text().splitlines(),i)
    x=[(a['protocol'],a['result'],float(a['elapsed_ms'])) for a in rows(folder/'radius_auth.csv')]
    y=[(a['familia'],a['resultado'],float(a['ms'])) for a in s if a['execucao']==i]
    check(x==y,i+' RADIUS')
print('3.080 hashes e campos de desempenho, tempos, fases e sondas conferidos.')
