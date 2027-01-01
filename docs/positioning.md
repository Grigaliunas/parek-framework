# Positioning PAREK against peer PQC migration guidance

This note places the **PAREK Framework (v0.4)** next to three widely cited references:

- ETSI *TR 104 016* — a repeatable quantum-safe migration framework `[ETSI-TR-104-016]`
- TNO *PQC Migration Handbook* (2nd ed.) — a practical national/organisational playbook `[TNO-PQC-HANDBOOK-2]`
- NIST NCCoE *SP 1800-38* volumes B and C — interoperability/performance and cryptographic discovery practice `[NIST-SP-1800-38B]`, `[NIST-SP-1800-38C]`

PAREK is **complementary**, not a replacement. Organisations should use ETSI for a standards-aligned migration skeleton, TNO for operational playbooks, and NIST NCCoE for discovery and interop evidence, then apply PAREK where they need quantitative scoring, EU/Lithuanian legal override wiring, CBOM/procurement artefacts, and turnkey starter files.

## Comparison table

| Dimension | PAREK (v0.4) | ETSI TR 104 016 `[ETSI-TR-104-016]` | TNO PQC Migration Handbook `[TNO-PQC-HANDBOOK-2]` | NIST NCCoE SP 1800-38B/C `[NIST-SP-1800-38B]`, `[NIST-SP-1800-38C]` |
| --------- | ------------ | ----------------------------------- | ------------------------------------------------ | -------------------------------------------------------------------- |
| **Scope** | Full five-stage lifecycle (P–A–R–E–K) for EU organisations, with Lithuanian binding milestones and handbook + tooling in one repo | Repeatable quantum-safe migration framework (process/architecture guidance for QSC programmes) | Practitioner migration handbook: inventory, prioritisation, hybrid transition, organisational change | Lab-backed migration practice: **38B** interop/performance of QR crypto; **38C** cryptographic discovery methods and tooling patterns |
| **Quantitative risk scoring (QARS)** | Yes — canonical multi-factor **QARS** with contiguous Low/Medium/High bands and a separate PAREK post-score floor (0.65) for the applicable system's documented LT high-risk classification under criteria 55.4.1–55.4.5, not a statutory numeric threshold; CLI in `scripts/qars_calc.py` | Process framing and risk discussion; not a named portable QARS calculator or band model | Strong qualitative/priority guidance; does not ship an equivalent open QARS formula + CLI | Focus on discovery fidelity and crypto performance/interop, not a national legal risk-score model |
| **EU / Lithuanian legal override integration** | Explicit mapping to NIS2, DORA, CRA, eIDAS 2, and **LT Government Resolution No. 185** (2027-05-01 / 2031-01-01 / 2036-01-01) with KAM/NKSC operationalisation | European standards body technical report; Member-State legal overrides are out of scope | Dutch/EU-oriented practice; national LT binding dates and 55.4.x override not built in | US NCCoE practice guides; US federal timelines differ from EU/LT binding obligations |
| **Supply-chain CBOM / procurement** | Dedicated §13: CycloneDX **CBOM**, SBOM↔CBOM linkage, PQC-ready procurement clauses, supplier tiers and attestations | Emphasises migration repeatability and crypto agility; CBOM/procurement depth is not the primary deliverable | Strong supplier and dependency awareness in migration planning | **38C** advances cryptographic discovery (feeds inventory quality); procurement annexes are not the core artefact set |
| **Turnkey starter artefacts** | Repo templates (`templates/`), QARS CLI, worked SME/enterprise examples, control-evidence matrix, bilingual portal [pqc.lt](https://www.pqc.lt/) | Spec/report text for adopters to instantiate | Handbook narrative and checklists; implementers still assemble local tooling | Demonstration architectures, test results, and discovery approaches — excellent references, not a single EU legal starter kit |

## How to combine them

1. **Use ETSI TR 104 016** as the standards-facing migration spine (repeatable stages, governance language that auditors recognise).
2. **Use the TNO handbook** for day-to-day programme craft: how teams discover crypto debt, sequence hybrid cut-overs, and avoid incomplete inventories.
3. **Use NIST SP 1800-38C** to harden *how* you find cryptography in binaries, protocols, and services; use **1800-38B** when selecting and validating algorithms/libraries for performance and interoperability.
4. **Use PAREK** to operationalise the above into scored priorities (**QARS**), Lithuanian/EU deadline compliance evidence, CBOM-centric supplier contracts, and files teams can run on day one.

## Fair reading of strengths

| Source | Where it leads | Where PAREK adds value without displacing it |
| ------ | -------------- | --------------------------------------------- |
| `[ETSI-TR-104-016]` | Normative process vocabulary for quantum-safe migrations | Concrete scoring, a PAREK policy floor separate from LT legal classification, and starter CBOM/QARS artefacts |
| `[TNO-PQC-HANDBOOK-2]` | Battle-tested migration storytelling and pitfalls | Machine-readable inventory/risk pipeline and EU/LT override wiring |
| `[NIST-SP-1800-38C]` | Cryptographic discovery depth | Binding milestone mapping and procurement/CBOM programme layer |
| `[NIST-SP-1800-38B]` | Interop and performance evidence for QR algorithms | Lifecycle governance (R/E/K) and continuous CBOM/KPI loop |

## Bottom line

PAREK sits in the **implementation and compliance packaging** layer: same migration problem as ETSI, TNO, and NIST NCCoE, with extra emphasis on quantitative QARS, EU/Lithuanian legal overrides, supply-chain CBOM/procurement, and turnkey repo artefacts. Cite peer sources as primary technical or national practice references; cite PAREK when you need a scored, EU/LT-aligned programme kit.
