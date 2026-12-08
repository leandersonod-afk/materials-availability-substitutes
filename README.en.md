# Materials Availability & Substitutes Engine (Supply Chain Analytics)

<p align="center">
  <img src="assets/substitutes_graph_preview.svg" alt="Materials Availability & Substitutes Graph" width="100%" />
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Idioma-Portugu%C3%AAs-0284c7?style=flat-square" alt="Portuguese"/></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B%20Stdlib-3776AB?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square" alt="CI"/>
</p>

## Overview
Python analytical engine for **Critical Material Availability** and **Stockout Mitigation via Approved Substitute Graphs**, supporting priority-ordered rules (`BIDIRECTIONAL`, `UPGRADE_ONLY`) while protecting substitute safety stock thresholds from cascading shortages.

## Quickstart

```bash
python -m src.substitutes_engine
python -m unittest discover -s tests -v
```

> **Governance Notice:** 100% synthetic catalog and stock levels.
