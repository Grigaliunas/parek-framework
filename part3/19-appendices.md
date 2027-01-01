---
title: "19 Appendices — Supporting Artefacts & Deep-Dive Material"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
---

# 19  Appendices – Supporting Artefacts & Deep‑Dive Material

> **Purpose** – enumerate supplementary artefacts that provide extra depth, raw data or worked examples referenced throughout the handbook. **Appendices A–M are not shipped in this repository**; they are **Planned** content for future handbook releases. Use shipped files in `templates/` and companion tools at **[pqc.lt](https://www.pqc.lt/)** / **[pqc.lt/en](https://www.pqc.lt/en/)** in the interim.


## Appendix catalogue (all **Planned**)

| ID | Working Title                                       | Intended Content (summary) | Format & Location (planned) |
|----|-----------------------------------------------------|----------------------------|------------------------------|
| **A** | Algorithm & Parameter Cheat‑Sheets | One‑page tables for ML‑KEM, ML‑DSA, SPHINCS+ parameters (security level, key sizes, cipher‑suite IDs). Useful for architects and auditors. | PDF — appendix bundle |
| **B** | CRQC Scenario Planning Worksheets | Excel model pre‑loaded with Fast/Baseline/Delayed threat horizons (§9.7) and Monte Carlo templates for budget impacts. | `.xlsx` |
| **C** | EU Regulatory Mapping Matrix | Pivot table mapping handbook sections, KPIs and reference architectures to NIS 2, DORA, CRA, eIDAS 2 articles. | `.xlsx` |
| **D** | Sample CBOM & Validation Report | Example Tier‑1 supplier CBOM JSON, DSSE signature, and automated validation output. | folder (see also `templates/cbom-example.cdx.json`) |
| **E** | Q-PQC-001 Supplier Questionnaire | Blank and filled‑in versions demonstrating expected depth of answers. | `.docx` |
| **F** | KPI Dictionary | Extended definitions, formulas and SQL/Grafana queries for every KPI in §15. | `.md` |
| **G** | Risk Formula Reference | Derivation of QARS weights, academic citations, sensitivity analysis plots. | PDF |
| **H** | Contract Annex Boilerplate | Full text of the PQC Annex with tracked‑changes commentary and CRA cross‑references. | `.docx` |
| **I** | Training Matrix & Syllabi | Detailed curricula, slide decks and lab guides for Dev‑Ops, IT Ops and Risk roles. | folder |
| **J** | Tool Installation Scripts | Bash/PowerShell scripts to deploy reference stack (OpenSSL 3.5 LTS, Envoy, Neo4j) `[OPENSSL-3.5]`. | folder |
| **K** | Lithuanian PQC Compliance Pack | KAM PQC guidelines `[LT-PQC-GUIDELINES]`, cryptography inventory guidelines `[LT-CRYPTO-INVENTORY-GAIRES]`, inventory template `[LT-CRYPTO-INVENTORY-FORM]`, NKSC reporting templates. | folder |
| **L** | High Quantum-Risk Self-Assessment Questionnaire | Internal worksheet derived from `[LT-PQC-GUIDELINES, Annex 1]` covering criteria 55.4.1–55.4.5. | `.xlsx` |
| **M** | Consolidated References (mirror of §20) | Citation-IDs and DOIs/URLs in BibTeX and RIS for academic re-use. | `.bib` |

Feel free to re‑letter or reorder appendices as the handbook matures; maintain unique IDs for citation stability.

## Next‑step actions

1. **Content owners** – draft each appendix in line with handbook revision **0.3** and programme priorities (no fixed freeze date).
2. **Editorial review** – ensure consistency with glossary and policy stack.
3. **Linking** – update in‑text references (e.g., “see Appendix C”) when an appendix moves from **Planned** to shipped.