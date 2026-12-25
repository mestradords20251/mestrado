"""Renderiza a figura com Graphviz e confere os identificadores dos enlaces."""
import csv,re,subprocess
from pathlib import Path
p=Path(__file__).resolve().parent/'topologia'
graph=(p/'figura1.dot').read_text()
with (p/'enlaces.csv').open() as f:edges={x['id']:set([x['no_a'],x['no_b']]) for x in csv.DictReader(f)}
if len(edges)!=14 or edges!={i:{a,b} for a,b,i in re.findall(r'"([^"]+)" -- "([^"]+)" \[label="  (\d+)"',graph)}:raise SystemExit('Grafo divergente')
(p.parent/'saida').mkdir(exist_ok=True)
subprocess.run(['dot','-Tpng','-Gdpi=150',str(p/'figura1.dot'),'-o',str(p.parent/'saida/figura1.png')],check=True)
