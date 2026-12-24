# AINA 2027 • Reprodutibilidade dos resultados

## 1. Campanha estendida V6R1

[Dados das 1.008 execuções](v6r1/metricas.csv) · [Análise consolidada original](v6r1/analise.json) · [Indicadores recalculados](resultados.txt)

O alvo é o serviço RADIUS. Cada um dos 112 blocos reúne três arquiteturas (A_IPV4, B_IPV6 e C_DUAL) e três condições (ECHO, FRAGMENT e SOURCE_VALIDATION). A chave de comparação é block, arm e vector. Cada execução compreende 60 s de referência, 60 s de estímulo e 120 s de recuperação.

O desfecho incident exige três intervalos consecutivos sem autenticação bem-sucedida durante o estímulo. Nenhum incidente foi registrado pelo critério. Isso não demonstra risco nulo. detection_s mede o tempo até o alerta e reaction_from_load_s registra o tempo total de reação desde o estímulo. Valores ausentes ficam fora das medianas. None significa ausência de observações para aquela medida. O indicador de latência é a mediana dos P95 por execução, convertida de segundos para ms. Os campos de sincronização NTP no início e no fim estão marcados como falsos nas 1.008 linhas. A análise usa tempos relativos.

Fonte dos dois arquivos originais — eduroam_resultados_v6r1.tar.gz, SHA-256 935a7c863975873b657a5463d013f60e88a0cba4c3245c94eb4e49bf6b9be794. A conferência do consolidado não substitui a auditoria individual dos arquivos da VM nova.

## 2. Campanhas anteriores

[30 iniciais](historico/iniciais30.txt) · [120 válidas](historico/execucoes.txt) · [Controles](historico/controle.csv) · [Desempenho](historico/desempenho.csv) · [Sondas AAA](historico/sondas.csv) · [Resumo AAA](historico/radius.csv) · [Tempos](historico/tempos.csv) · [Estatísticas](historico/estatisticas.csv)

As 30 iniciais integram as 120. Não somar os conjuntos. O alvo anterior era APP-IPERF. D0 indica observação e D1 mitigação local. As 160 séries vêm das estatísticas do receptor iPerf3. As 5.414 respostas aceitas correspondem a sondas RADIUS, sem o ciclo completo IEEE 802.1X. Em DUAL há dois fluxos por execução e o tempo conjunto D1 é o maior tempo entre as famílias.

![Perda média por grupo](historico/grafico.svg)

A auditoria na VM original informada pelo pesquisador confirmou as 5.961 entradas dos manifestos, inclusive as 800 ausentes da cópia de trabalho. Essa coleção inclui ensaios adicionais e não abrange a V6R1. Os PCAP e logs brutos permanecem privados.

## 3. Conferência local

Baixe a pasta inteira. Execute com Python 3.9 ou superior, sem dependências externas.

```bash
python3 reproduzir.py
```

[Script de análise](reproduzir.py) · [SHA-256 dos arquivos publicados](SHA256SUMS)

O script verifica os hashes, a matriz V6R1, as contagens de incidentes e aceites e as medianas de detecção contra o JSON. Recalcula também indicadores de latência, perda e tempo de resposta. O escopo é a conferência dos resultados selecionados. Não inclui a execução do laboratório nem a reprodução de todos os testes estatísticos e figuras.
