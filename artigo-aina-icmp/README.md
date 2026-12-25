# AINA 2027 • ICMP e ICMPv6 em uma infraestrutura eduroam emulada

**Recorte do artigo** — 120 execuções formais na VM original, incluindo as 30 iniciais. O conjunto estendido de 1.008 execuções pertence a outro protocolo e não entra em nenhum cálculo desta pasta.

[Começar pelo roteiro](ROTEIRO.md) · [Topologia e endereços](topologia/README.md) · [Método e variáveis](METODO.md) · [Evidências e limites](EVIDENCIAS.md)

![Figura 1. Grafo dos 15 nós. Os números dos 14 enlaces correspondem ao cadastro.](topologia/figura1.png)

## Resultados disponíveis

| Resultado | Série inicial | Série formal do artigo |
|---|---|---|
| Identificadores válidos | [30 execuções](dados/VALID_RUNS_30.txt) | [120 execuções](dados/VALID_RUNS_120.txt) |
| Tabela 2 • Perda, Welch e Holm | [CSV](referencia/30/tabela2.csv) | [CSV](referencia/120/tabela2.csv) |
| Tabela 3 • Detecção e atuação | [CSV](referencia/30/tabela3.csv) | [CSV](referencia/120/tabela3.csv) |
| Tabela 4 • Respostas AAA e latência | [CSV](referencia/30/tabela4.csv) | [CSV](referencia/120/tabela4.csv) |
| Vazão e jitter | [CSV](referencia/30/rede.csv) | [CSV](referencia/120/rede.csv) |
| Figura 2 • Tempo até a mitigação | [Imagem](referencia/30/figura2.png) | [Imagem](referencia/120/figura2.png) |
| Tempo conjunto e perda IPv4 | [Pearson](referencia/30/pearson.csv) | [Pearson](referencia/120/pearson.csv) |

A coluna inicial é um recálculo pelo método do artigo. A Tabela 1 compara trabalhos da literatura e a Tabela 5 é uma síntese interpretativa dos autores. Nenhuma das duas deriva diretamente dos CSV experimentais.

![Figura 2. Séries D1 da campanha formal](referencia/120/figura2.png)

Cada caixa representa os quartis, a linha branca indica a mediana e o triângulo marca a média. Os tempos conjuntos da pilha dupla estão em [figura2_dados.csv](referencia/120/figura2_dados.csv).

## Arquivos de entrada

[Desempenho](dados/desempenho.csv) · [Tempos D1](dados/tempos.csv) · [Sondas sem identificação pessoal](dados/sondas.csv) · [Controles](dados/controle.csv) · [Código de análise](analisar.py)

A análise dos CSV funciona sem GNS3 e sem acesso ao repositório privado. A validação das capturas e a conferência dos dados diretamente na origem exigem o pacote restrito. O roteiro distingue essas etapas da repetição da coleta.
