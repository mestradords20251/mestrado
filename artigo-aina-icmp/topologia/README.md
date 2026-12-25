# Figura 1 • Topologia lógica

![Topologia com nós e enlaces numerados](figura1.png)

Os números identificam as linhas de [enlaces.csv](enlaces.csv). A posição dos nós é esquemática. O cadastro deriva da documentação do projeto de 22/12/2026, posterior à coleta. São 11 contêineres, três switches e um NAT. O esquema pode ser gerado novamente com Graphviz por meio de `dot -Tpng -Gdpi=150 figura1.dot -o figura1.png`.

[Projeto portátil GNS3 no repositório](https://github.com/mestradords20251/mestrado/blob/main/projeto_mestrado_gns3.gns3project) · [Nós em CSV](nos.csv)

## Verificação sem inicializar os nós

Na raiz da pasta do artigo, execute `python3 conferir_topologia.py ../projeto_mestrado_gns3.gns3project`. O leitor abre o arquivo em memória e compara os nós e as extremidades dos enlaces com os CSV. Não executa os dispositivos. O teste não certifica as imagens nem a configuração histórica. Em caso de diferença, confira se escolheu a exportação com o nó MGMT-INTERNET.

Para inspeção visual, em um ambiente de laboratório isolado, importe uma cópia do projeto portátil no GNS3 2.2.54, mantenha os nós desligados e confira a lista abaixo. Confira as imagens instaladas com o inventário de dezembro. O projeto portátil depende de imagens Docker compatíveis. Mantenha o NAT desconectado para inspeção isolada.

## Nós e interfaces


| Nó e função | Interfaces IPv4 / IPv6 (prefixos) | Imagem / serviço |
|---|---|---|
| ATTACKER-1 — origem 1 | eth0: 10.200.0.101/24; fd10:200::101/64 | eduroam-attacker:2026; gerador ICMP/ICMPv6 |
| ATTACKER-2 — origem 2 | eth0: 10.200.0.102/24; fd10:200::102/64 | eduroam-attacker:2026; gerador ICMP/ICMPv6 |
| ATTACKER-3 — origem 3 | eth0: 10.200.0.103/24; fd10:200::103/64 | eduroam-attacker:2026; gerador ICMP/ICMPv6 |
| ISP-SIM — rede externa simulada | Ethernet0–7; portas 0–4 utilizadas | Switch Ethernet GNS3; VLAN 1 access; sem IP no plano de comutação |
| EDGE — roteamento de borda | eth0: 10.200.0.1/24; fd10:200::1/64. eth1: 10.10.0.1/30; fd10::1/64 | eduroam-edge:2026; roteamento IPv4/IPv6 e rotas estáticas |
| FW-IDS — inspeção e filtragem local | eth0: 10.10.0.2/30; fd10::2/64. eth1: 10.10.10.1/24; fd10:10::1/64. eth2: 10.10.20.1/24; fd10:20::1/64. eth3: 10.10.25.1/24; fd10:25::1/64. eth4: 10.10.40.1/24; fd10:40::1/64 | eduroam-fwids:2026-udp-validated; roteamento, Suricata e nftables |
| ACCESS-SW — rede cliente | Ethernet0–7; portas 0–1 utilizadas | Switch Ethernet GNS3; VLAN 1 access; sem IP |
| CLIENT-LEGIT — cliente legítimo | eth0: 10.10.10.20/24; fd10:10::20/64 | eduroam-client:2026; iPerf3, radtest |
| RADIUS-SP — domínio visitado | eth0: 10.10.20.10/24; fd10:20::10/64 | eduroam-radius-sp:2026-validated; FreeRADIUS proxy/AAA |
| RADIUS-FED — federação | eth0: 10.10.25.10/24; fd10:25::10/64. eth1: 10.10.30.1/30; fd10:30::1/64 | eduroam-radius-fed:2026-validated; FreeRADIUS proxy; roteamento |
| RADIUS-IDP — instituição de origem | eth0: 10.10.30.2/30; fd10:30::2/64 | eduroam-radius-idp:2026-validated; FreeRADIUS, decisão de autenticação |
| SERVICES-SW — rede de serviços | Ethernet0–7; portas 0–2 utilizadas | Switch Ethernet GNS3; VLAN 1 access; sem IP |
| APP-IPERF — serviço/alvo de perturbação | eth0: 10.10.40.20/24; fd10:40::20/64 | eduroam-app:2026; servidor iPerf3 UDP e alvo ICMP |
| METRICS — nó de apoio à coleta | eth0: 10.10.40.30/24; fd10:40::30/64 | eduroam-metrics:2026; coleta auxiliar; scripts formais gravam os arquivos na VM |
| MGMT-INTERNET — apoio à gestão | nat0; backend virbr0; endereçamento do NAT não declarado no projeto | Nó NAT nativo GNS3; não é o alvo nem fonte dos ensaios |

Todos os endereços são de laboratório. Os gateways dos hosts finais são os roteadores dos respectivos segmentos; o EDGE tem rotas para redes internas via FW-IDS. O FW-IDS encaminha a rede do IDP via FED. A identificação de distribuição Linux e versão por imagem exige inspeção dos binários e /etc/os-release; os rótulos acima são as imagens efetivas declaradas no projeto.

## Enlaces

| Nº | Nó / interface A | Nó / interface B |
|---|---|---|
| 1 | ATTACKER-1 eth0 | ISP-SIM Ethernet0 |
| 2 | ATTACKER-2 eth0 | ISP-SIM Ethernet1 |
| 3 | ATTACKER-3 eth0 | ISP-SIM Ethernet2 |
| 4 | EDGE eth0 | ISP-SIM Ethernet3 |
| 5 | EDGE eth1 | FW-IDS eth0 |
| 6 | CLIENT-LEGIT eth0 | ACCESS-SW Ethernet0 |
| 7 | FW-IDS eth1 | ACCESS-SW Ethernet1 |
| 8 | FW-IDS eth2 | RADIUS-SP eth0 |
| 9 | FW-IDS eth3 | RADIUS-FED eth0 |
| 10 | FW-IDS eth4 | SERVICES-SW Ethernet0 |
| 11 | APP-IPERF eth0 | SERVICES-SW Ethernet1 |
| 12 | METRICS eth0 | SERVICES-SW Ethernet2 |
| 13 | MGMT-INTERNET nat0 | ISP-SIM Ethernet4 |
| 14 | RADIUS-FED eth1 | RADIUS-IDP eth0 |

Os 14 enlaces são Ethernet virtuais de GNS3, todos com filters={} e suspend=false no project.gns3. Não existe capacidade nominal, latência artificial, jitter artificial ou perda artificial explicitamente configurada nesses registros. Isso não equivale a velocidade física determinada nem atraso/perda efetivos iguais a zero. A capacidade disponível e o atraso observado dependem do processamento da VM, do mecanismo de emulação e dos contêineres. A vazão oferecida de 1 Mbit/s por família é uma configuração do iPerf3, não a velocidade do enlace.

O caminho do tráfego de perturbação é ATTACKER → ISP-SIM → EDGE → FW-IDS → SERVICES-SW → APP-IPERF. O tráfego legítimo atravessa ACCESS-SW e FW-IDS até APP-IPERF. O caminho AAA é CLIENT-LEGIT → ACCESS-SW → FW-IDS → RADIUS-SP → FW-IDS → RADIUS-FED → RADIUS-IDP. O nó METRICS é auxiliar; não constitui passagem obrigatória do tráfego.

**IEEE 802.1X.** não foi realizado o ciclo completo de acesso IEEE 802.11/802.1X/EAP, nem associação real de estação Wi-Fi a AP. Foram emitidas sondas AAA por radtest, com requisições RADIUS Access-Request e respostas Access-Accept, atravessando a cadeia SP–FED–IDP. Portanto, a métrica avalia o serviço RADIUS, não o tempo de autenticação integral eduroam.

