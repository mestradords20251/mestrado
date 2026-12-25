# Roteiro para verificação independente

## 1. Obter a versão e confirmar o recorte

Use Ubuntu ou outro Linux com Git e Python 3.12 com venv. O código foi testado com Python 3.12.16. No Windows, os comandos podem ser usados no WSL com Ubuntu. Reserve uma pasta nova. Para tornar a citação permanente, registre o identificador retornado por git rev-parse.

```bash
git clone --depth 1 https://github.com/mestradords20251/mestrado.git
cd mestrado/artigo-aina-icmp
git rev-parse HEAD
sha256sum -c SHA256SUMS
wc -l dados/VALID_RUNS_*.txt
```

Se recebeu apenas o ZIP do roteiro, extraia a pasta e entre em artigo-aina-icmp. Nesse caso pule os comandos Git. Os arquivos de entrada são compartilhados pelas duas séries. Nunca some 30 e 120.

## 2. Recalcular os indicadores sem executar tráfego

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analisar.py
```

O instalador precisa de acesso ao índice de pacotes. Depois da instalação, a análise é local. O programa verifica os dados, seleciona as repetições por identificador, gera os CSV e gráficos em `saida/30/` e `saida/120/` e compara os números com `referencia/`. Os gráficos podem variar visualmente conforme fontes e sistema. Os CSV de referência permanecem preservados. A comparação usa tolerância relativa de 10⁻⁸ e absoluta de 10⁻¹².

| Conferência | Série de 30 | Série de 120 |
|---|---:|---:|
| Repetições por combinação | 5 | 20 |
| Séries iPerf3 | 40 | 160 |
| Respostas ACCEPT | 1.362 | 5.414 |
| Execuções D1 na Figura 2 | 15 | 60 |
| Média D1 IPv4 em segundos | 3,941934 | 4,410224 |
| Média D1 IPv6 em segundos | 3,519078 | 4,014515 |
| Média D1 Dual Stack em segundos | 7,465635 | 8,471069 |

Exemplo para conferir uma observação — procure DUAL_D1_ICMP_R01 em dados/controle.csv, dados/desempenho.csv e dados/tempos.csv. As duas famílias pertencem à mesma repetição. Confira o maior dos tempos totais em saida/120/figura2_dados.csv. No cálculo de Pearson, a perda usada é a IPv4 dessa mesma execução.

## 3. Conferir a topologia

Na pasta do artigo, com o projeto disponível na raiz do clone, execute:

```bash
python conferir_topologia.py ../projeto_mestrado_gns3.gns3project
```

Para arquivo em outra pasta, passe o caminho correspondente. Compare com a [Figura 1 e o cadastro](topologia/README.md). A verificação estrutural e a revisão das configurações podem ser feitas sem iniciar o laboratório. O projeto portátil é externo ao ZIP deste roteiro.

## 4. Validar os originais com acesso restrito

Quem já tem acesso de leitura pode procurar a [versão privada icmp-30-120-v1](https://github.com/mestradords20251/eduroam-docker-images/releases/tag/icmp-30-120-v1). O link é o destino previsto. Se o acesso ou a publicação estiver pendente, use a pasta original runs autorizada. Não inclua PCAP, tokens ou logs de autenticação no repositório público.

Baixe os anexos da versão, incluindo SHA256SUMS, ORIGINAIS.sha256, as duas listas, LEIA-ME.md e todas as partes numeradas, para uma pasta vazia. Os arquivos automáticos de código-fonte do GitHub não contêm esses anexos. Em uma pasta com espaço para os anexos e cerca de 17 GiB de conteúdo expandido, ajuste o caminho do download e execute em Bash:

```bash
ARTIGO="$PWD"
(
  set -eo pipefail
  cd "$HOME/Downloads/icmp-30-120-v1"
  sha256sum -c SHA256SUMS
  mkdir restaurado
  cat colecao.tar.gz.part* | tar -xzf - -C restaurado
  python3 "$ARTIGO/conferir_originais.py" "$PWD/restaurado/runs"
)
```

Na VM de origem é possível dispensar a restauração. Execute da pasta do artigo:

```bash
python3 conferir_originais.py /opt/eduroam-experiment/runs
```

O verificador lê os 3.080 arquivos, inclusive os 360 PCAP, e compara seus hashes. Também confronta as medições estruturadas com os CSV públicos. Não executa os scripts históricos ou interpreta cada pacote.

## 5. Registrar a verificação

Anote commit, versão do Python, resultados dos verificadores e eventuais divergências. Se um hash falhar, preserve o arquivo e compare a versão de origem antes de prosseguir. Não regenere o manifesto para ocultar a falha. Veja em [Evidências](EVIDENCIAS.md) os limites para repetir a coleta em outro host.

Com Graphviz instalado, use `python3 gerar_figura1.py` na pasta do artigo para recriar a figura em `saida/figura1.png` e conferir a numeração dos enlaces.
