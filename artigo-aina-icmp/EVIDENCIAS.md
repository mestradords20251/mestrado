# Evidências, versões e lacunas

| Escopo | Conteúdo e conferência |
|---|---|
| Público | Os quatro CSV, as duas listas, a topologia documentada, as figuras, os scripts de análise e os manifestos desta pasta permitem recalcular os indicadores apresentados. |
| Original das séries válidas | 3.080 entradas em 120 manifestos, incluindo 360 PCAP. O [índice de hashes](dados/ORIGINAIS.sha256) usa caminhos relativos à pasta runs. Os 120 manifestos são adicionais. |
| Coleção mais ampla | A auditoria informada pelo pesquisador na VM de origem confirmou 5.961 de 5.961 entradas. As 800 ausentes na cópia de trabalho, incluindo 665 PCAP e 135 logs, foram encontradas com hash correspondente na origem. Esse total abrange ensaios fora do recorte. |
| Arquivo restrito | A preparação do pacote foi confirmada na origem. A efetiva disponibilidade da Release e a permissão da leitora devem ser verificadas separadamente. |

## Ambiente documentado

[Inventário](https://github.com/mestradords20251/mestrado/blob/main/metadados.txt) · [Imagens](https://github.com/mestradords20251/mestrado/blob/main/imagens.tsv) · [Manifesto da exportação](https://github.com/mestradords20251/mestrado/blob/main/SHA256SUMS) · [Instalador para revisão](https://github.com/mestradords20251/mestrado/blob/main/instalar_vm.sh)

Host informado com Windows 11 e Oracle VirtualBox. GNS3 2.2.54 e Docker em VM Ubuntu. Os JSON da coleta registram kernel 6.8.0-139-generic. O inventário posterior registra Ubuntu 24.04.2 LTS, kernel 6.8.0-155-generic, Docker 29.1.3, quatro processadores lógicos visíveis e raiz LVM de 97 GB. Em dezembro foram observados 7,7 GiB de RAM antes de ampliação e 9,7 GiB depois. Esses valores não demonstram as alocações na época da coleta.

## Para repetir a coleta em outra infraestrutura

Este pacote reproduz a análise e documenta a topologia. Uma replicação independente da coleta requer ainda os itens a seguir. Registrar eventuais substituições de versão como diferenças de ambiente.

- Confirmar o inventário histórico do host, a versão do VirtualBox, as alocações da VM e os limites de recursos dos contêineres.
- Verificar o projeto portátil de 15 nós e os IDs das imagens Docker com a exportação autorizada. A tabela de imagens não contém os binários. Não disponibilizar segredos RADIUS nem credenciais.
- Conciliar Suricata 7.0.2 citado no texto com 7.0.3 da calibração e FreeRADIUS 3.2.6 citado com 3.2.10 das imagens de dezembro. Conferir tcpdump, radtest, nftables e, se utilizado, Wireshark.
- Identificar no acervo controlado a revisão do orquestrador e das políticas de detecção e mitigação correspondente aos hashes de metadata.json. Os scripts de geração de perturbações e segredos de laboratório não integram a distribuição pública.
- Preservar os registros de relógio, a política de validação, as tentativas rejeitadas e a relação das substituições. Não atribuir à campanha histórica a configuração de um host atual.
- Verificar a leitura das evidências pela orientadora em conta autorizada. Usar o manifesto SHA-256 da pasta do artigo para dados públicos e o da Release para os anexos de transporte.

O manifesto público detecta diferenças em relação aos arquivos distribuídos. Não substitui a comprovação de autoria nem certifica a execução do experimento em outro laboratório.
