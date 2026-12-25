# Artigo AINA 2027 • ICMP e ICMPv6

[**Roteiro, topologia e dados das 30 e 120 execuções**](artigo-aina-icmp/README.md)

As 30 primeiras execuções integram as 120. A campanha de 1.008 execuções é um estudo separado e não integra o artigo.


## Experimental environment and reproducibility

The preserved Docker images, original experimental scripts,
configuration archives and historical evidence packages are
provided in the GitHub release:

https://github.com/mestradords20251/mestrado/releases/tag/ambiente-experimental-v1.0

Release assets have their own SHA-256 integrity manifests.

### Computational reproduction

Install the Python dependencies listed in
artigo-aina-icmp/requirements.txt and Graphviz:

    sudo apt-get install graphviz

Run:

    python3 aina-reproducibilidade/reproduzir.py

    cd artigo-aina-icmp
    python3 analisar.py
    python3 gerar_figura1.py

These procedures were successfully tested on December 25, 2026.

The historical dataset contains 120 valid executions,
including the initial 30 executions. The extended V6R1
campaign contains 1008 valid executions, totaling 1128
unique valid executions.

Computational reproduction of selected indicators has
been verified. Independent experimental replication
remains to be tested.
