"""Reprodução offline dos resultados selecionados das campanhas ICMP."""
from pathlib import Path
import csv, hashlib, collections, sys
import numpy as np
from scipy.stats import ttest_ind, pearsonr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
base=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok: raise SystemExit(msg)
def rows(n):
    with (base/'dados'/n).open(encoding='utf8') as f:return list(csv.DictReader(f))
def write(n,head,values):
    with (out/n).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(head.split());w.writerows(values)
def ids(n):return (base/'dados'/f'VALID_RUNS_{n}.txt').read_text().splitlines()
def key(r):return (r['execucao'],r['familia'])
def mean(x):return float(np.mean(x))
for line in (base/'DADOS.sha256').read_text().splitlines():
    h,p=line.split('  ',1)
    check(hashlib.sha256((base/p).read_bytes()).hexdigest()==h,'Divergência: '+p)
check(len(set(ids(30)))==30 and set(ids(30))<set(ids(120)) and len(set(ids(120)))==120,'Listas incorretas')
D,S,T,C=map(rows,['desempenho.csv','sondas.csv','tempos.csv','controle.csv'])
check(len(C)==120 and {x['execucao'] for x in C}==set(ids(120)),'Controles incompletos')
for r in C:
    check(r['conforme']=='True' and all(abs(float(r[k])-v)<=1 for k,v in zip(['referencia_s','perturbacao_s','recuperacao_s','total_s'],[60,60,120,240])),r['execucao'])
for n in (30,120):
    out=base/'saida'/str(n);out.mkdir(parents=True,exist_ok=True)
    runs=set(ids(n))
    select=lambda a:[r for r in a if r['execucao'] in runs]
    d,s,t=map(select,[D,S,T])
    expected={(i,f) for i in runs for f in ['IPv4','IPv6'] if i.startswith(('DUAL',f[-2:].upper()))}
    check(collections.Counter(map(key,d))==collections.Counter(expected),'iPerf incompleto')
    check(collections.Counter(map(key,t))==collections.Counter(k for k in expected if '_D1_' in k[0]),'Tempos incompletos')
    check(len(s)==(1362 if n==30 else 5414) and set(map(key,s))==expected and all(r['resultado']=='ACCEPT' for r in s),'RADIUS divergente')
    loss=[];rad=[];tim=[];perf=[];ps=[]
    def group(a,g,c,f):return [r for r in a if r['familia']==f and r['execucao'].startswith(g+'_'+c+'_')]
    for g,f in [('V4','IPv4'),('V6','IPv6'),('DUAL','IPv4'),('DUAL','IPv6')]:
        a=[]
        for c in ('D0','D1'):
            b=group(d,g,c,f)
            check(len(b)==n//6,'Célula incompleta')
            a.append([float(r['perda_pct']) for r in b])
            perf.append([g,f,c,*[mean([float(r[k]) for r in b]) for k in ('vazao_Mbit_s','jitter_ms')]])
            z=[float(r['ms']) for r in group(s,g,c,f)]
            rad.append([g,f,c,len(z),mean(z),np.percentile(z,95,method='linear')])
        p=float(ttest_ind(*a,equal_var=False).pvalue)
        ps.append(p)
        loss.append([g,f,mean(a[0]),mean(a[1]),mean(a[1])-mean(a[0]),p])
        b=group(t,g,'D1',f)
        tim.append([g,f,len(b),*[mean([float(r[k]) for r in b]) for k in ('deteccao_s','atuacao_s','total_s')]])
    adjusted=0
    for j,i in enumerate(sorted(range(4),key=ps.__getitem__)):
        adjusted=max(adjusted,min(1.,(4-j)*ps[i]));loss[i].append(adjusted)
    write('tabela2.csv','cenario familia D0_pct D1_pct delta_pp p_welch p_holm',loss)
    write('tabela3.csv','cenario familia n deteccao_s atuacao_s total_s',tim)
    write('tabela4.csv','cenario familia condicao respostas media_ms p95_ms',rad)
    write('rede.csv','cenario familia condicao vazao_Mbit_s jitter_ms',perf)
    total={i:max(float(r['total_s']) for r in t if r['execucao']==i) for i in runs if '_D1_' in i}
    v4={r['execucao']:float(r['perda_pct']) for r in group(d,'DUAL','D1','IPv4')}
    z=sorted(v4)
    corr=pearsonr([total[i] for i in z],[v4[i] for i in z])
    write('pearson.csv','n r p',[[len(z),*corr]])
    write('figura2_dados.csv','execucao total_s',[(i,total[i]) for i in sorted(total)])
    data=[[total[i] for i in sorted(total) if i.startswith(g+'_')] for g in ['V4','V6','DUAL']]
    fig,ax=plt.subplots(figsize=(7.6,4.4),layout='constrained')
    boxes=ax.boxplot(data,tick_labels=['IPv4','IPv6','Dual stack'],showmeans=True,patch_artist=True,
        meanprops=dict(marker='^',markerfacecolor='#ffbf47',markeredgecolor='#163149'),medianprops=dict(color='white',linewidth=2))
    for b,c in zip(boxes['boxes'],['#256789','#18736b','#673c81']):b.set_facecolor(c)
    ax.set_ylabel('T1 → T3 (s)');ax.set_title(f'Tempo de mitigação em D1  •  {n//6} execuções por grupo',loc='left')
    ax.set_axisbelow(True);ax.grid(axis='y',alpha=.22)
    fig.savefig(out/'figura2.png',dpi=180);plt.close(fig)
    print(n,'execuções |',len(s),'ACCEPT | médias D1',*[round(mean(x),6) for x in data],'| Pearson',corr)
    for ref in (base/'referencia'/str(n)).glob('*.csv'):
        actual=(out/ref.name).read_text().splitlines();refrows=ref.read_text().splitlines()
        check(len(actual)==len(refrows),ref.name)
        for a,b in zip(csv.reader(actual),csv.reader(refrows)):
            check(len(a)==len(b),ref.name)
            for x,y in zip(a,b):
                if x!=y:check(np.isclose(float(x),float(y),rtol=1e-8,atol=1e-12),ref.name)
