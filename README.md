# Materials Availability & Substitutes Engine (Supply Chain Analytics)

<p align="center">
  <img src="assets/substitutes_graph_preview.svg" alt="Materials Availability & Substitutes Graph" width="100%" />
</p>

<p align="center">
  <a href="README.en.md"><img src="https://img.shields.io/badge/Language-English-1d4ed8?style=flat-square" alt="English"/></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B%20Stdlib-3776AB?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/Supply%20Chain-Availability%20%26%20Substitutes-10b981?style=flat-square" alt="Supply Chain"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square" alt="CI"/>
</p>

## Visão Geral
Motor em Python para **Disponibilidade de Materiais Críticos** e **Resolução de Rupturas via Grafo de Materiais Substitutos**, respeitando prioridades técnicas (`BIDIRECTIONAL` vs `UPGRADE_ONLY`) e protegendo o estoque de segurança dos itens substitutos contra rupturas em cascata.

## Como Executar

```bash
python -m src.substitutes_engine
python -m unittest discover -s tests -v
```

> **Governança:** Catálogo e saldos **100% sintéticos**.
