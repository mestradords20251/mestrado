# Desenho e rastreabilidade das medições

## Seleção das execuções

O estudo usa três configurações IP (V4, V6 e DUAL) cruzadas com D0 (monitoramento) e D1 (monitoramento com mitigação local). O identificador indica configuração, condição, ICMP e repetição. A seleção é pelas listas válidas, sem pilotos. R01 a R05 compõem a série inicial e R01 a R20 a série completa. V6_D0_ICMP_R04 e DUAL_D1_ICMP_R07 foram substituídas pelas respectivas RETRY01 após falhas temporais. Os índices não caracterizam pares aleatorizados.

A família varia nos fluxos experimentais. A desativação da outra pilha em todo o sistema operacional não foi comprovada. O serviço APP-IPERF recebeu o tráfego experimental, enquanto a cadeia RADIUS foi observada por sondas. As três origens foram mantidas. O volume simultâneo agregado em pilha dupla foi maior. Essa diferença limita inferências sobre um efeito exclusivo do protocolo.

Cada execução cobre 60 s de referência, 60 s de perturbação e 120 s de recuperação. Os intervalos T0–T1, T1–T5, T5–T6 e o total T0–T6 têm tolerância individual de 1 s. As médias de desempenho usadas aqui abrangem os 240 s. A coleta usa um relógio comum da VM Linux. O histórico NTP não foi comprovado. A granularidade de nanossegundos do registro não determina sua exatidão.

## Instrumentos e campos

| Variável | Origem | Transformação |
|---|---|---|
| Perda (%) | legit_iperf_v4.json ou legit_iperf_v6.json • end.sum_received.lost_percent | Percentual do receptor, média dos percentuais por execução |
| Vazão (Mbit/s) | mesmos JSON • end.sum_received.bits_per_second | Dividir por 1.000.000 |
| Jitter (ms) | mesmos JSON • end.sum_received.jitter_ms | Estimativa UDP do receptor |
| Latência AAA (ms) | radius_auth.csv • elapsed_ms | Média e P95 linear de todas as respostas registradas por cenário, condição e família |
| Respostas | radius_auth.csv • protocol e result | Contagem de ACCEPT por grupo |
| Detecção (s) | d1_timing.json • IPv4 ou IPv6 • T1_to_T2_seconds | Início observado até leitura do alerta |
| Atuação (s) | d1_timing.json • T2_to_T3_seconds | Leitura do alerta até retorno da instalação da regra |
| Total (s) | d1_timing.json • T1_to_T3_seconds | Diferença T3−T1, máximo por execução para a Figura 2 em pilha dupla |

Os JSON do iPerf3 3.16 correspondem ao fluxo UDP CLIENT-LEGIT → APP-IPERF, 1 Mbit/s por família, 240 s, um fluxo por família e buffer solicitado de 1 MiB. Portas 5203 e 5204. Em DUAL, os dois fluxos são simultâneos.

O CLIENT-LEGIT usou radtest para enviar solicitações ao RADIUS-SP em UDP 1812, com encaminhamento SP–FED–IDP. A pausa após a sequência foi de 5 s e as famílias foram sondadas sequencialmente. A medição inclui a chamada ao contêiner. As sondas não medem associação Wi-Fi, EAPOL ou todo o ciclo IEEE 802.1X. As 5.414 respostas não equivalem a repetições independentes.

O Suricata detectou eventos no FW-IDS. A calibração documenta AF_PACKET na eth0. A automação observou os alertas em suricata_eve.json e o nftables aplicou a mitigação local em D1. nftables_d1_final.txt contém os contadores. T2 inclui espera da automação. T3 não identifica necessariamente o primeiro descarte. Os tempos de atuação em D0 não se aplicam.

O tcpdump foi registrado em FW-IDS, RADIUS-SP e RADIUS-FED com interface any, resolução desativada, captura completa e escrita imediata. Nos proxies houve seleção da porta 1812. Os arquivos são fw.pcap, radius-sp.pcap e radius-fed.pcap. Não há comprovação da utilização do Wireshark nos cálculos.

## Estatística

A Tabela 2 usa teste t de Welch bilateral, independente, com quatro contrastes por série. Delta é D1 − D0 em pontos percentuais. Holm ordena os quatro valores-p, multiplica pelos fatores 4, 3, 2 e 1 e aplica máximo cumulativo limitado a 1. As análises pareadas da pasta histórica não são usadas. A Tabela 3 mantém as famílias separadas. Na Tabela 4, o P95 é calculado sobre as sondas agrupadas e não pela média de percentis. Na Figura 2 os bigodes seguem 1,5 vez a amplitude interquartil. A correlação de Pearson compara a perda IPv4 com o tempo máximo das famílias em cada uma das 20 repetições DUAL D1. Resultado esperado da série formal — r ≈ 0,579 e p ≈ 0,0075.
