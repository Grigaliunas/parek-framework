# PAREK Framework – EU Post-Quantum Cryptography Transition Handbook

Welcome to the **PAREK Framework** repository. Here you will find the full Markdown source, assets and build tooling for the *PAREK Framework: EU Post-Quantum Cryptography Transition Handbook*.

*Companion bilingual portal & interactive toolset →* [**https://www.pqc.lt**](https://www.pqc.lt) ([English](https://www.pqc.lt/en/))\
*Contact →* [OpenPGP public key](https://keys.openpgp.org/vks/v1/by-fingerprint/C50563680363AC9BA62A988914EFFC0894F42364) (fingerprint `C505 6368 0363 AC9B A62A 9889 14EF FC08 94F4 2364`)

---

## What is the Handbook?

The handbook is a practitioner-oriented guide that stitches together the latest EU regulations, NIST standards, and academic research into a five-stage lifecycle—**P**ost-quantum asset & algorithm inventory, **A**ssessment of quantum risk, **R**oad-mapping & readiness planning, **E**xecution & migration, and **K**ey-governance & continuous improvement (P-A-R-E-K).

This repository keeps each numbered section in its **own Markdown file** so you can:

- **Edit chapters independently** via pull requests.
- **Generate PDFs** with Pandoc (`./scripts/build-pdf.sh`).
- **Score quantum risk** with the dependency-free QARS CLI (`./scripts/qars_calc.py`).
- **Track issues** per chapter.

---

## Handbook Table of Contents

Below you’ll see the official ToC (gap-free numbering). Each bullet links to the corresponding Markdown file that lives in this repo.

### Front Matter

| # | Section                             | Source File |
| - | ----------------------------------- | ----------- |
| 1 | Document Control & Revision History | [front-matter/01-document-control.md](front-matter/01-document-control.md) |
| 2 | Executive Summary                   | [front-matter/02-executive-summary.md](front-matter/02-executive-summary.md) |
| 3 | Purpose, Scope & Audience           | [front-matter/03-purpose-scope.md](front-matter/03-purpose-scope.md) |
| 4 | Regulatory & Strategic Context      | [front-matter/04-regulatory-context.md](front-matter/04-regulatory-context.md) |

### Part I – Foundations

| # | Section                  | Source File |
| - | ------------------------ | ----------- |
| 5 | Quantum Threat Landscape | [part1/05-quantum-threat-landscape.md](part1/05-quantum-threat-landscape.md) |
| 6 | PQC Methodology          | [part1/06-pqc-methodology.md](part1/06-pqc-methodology.md) |
| 7 | Framework Overview       | [part1/07-framework-overview.md](part1/07-framework-overview.md) |

### Part II – PAREK Lifecycle

| #  | Section                                      | Source File |
| -- | -------------------------------------------- | ----------- |
| 8  | P – Post-Quantum Asset & Algorithm Inventory | [part2/08-inventory.md](part2/08-inventory.md) |
| 9  | A – Assessment of Quantum Risk               | [part2/09-risk-assessment.md](part2/09-risk-assessment.md) |
| 10 | R – Road-mapping & Readiness Planning        | [part2/10-roadmap.md](part2/10-roadmap.md) |
| 11 | E – Execution & Migration                    | [part2/11-execution.md](part2/11-execution.md) |
| 12 | K – Key-governance & Continuous Improvement  | [part2/12-key-governance.md](part2/12-key-governance.md) |

### Part III – Enablers & Annexes

| #  | Section                                   | Source File |
| -- | ----------------------------------------- | ----------- |
| 13 | Supply-Chain Integration                  | [part3/13-supply-chain.md](part3/13-supply-chain.md) |
| 14 | Roles, Responsibilities & RACI            | [part3/14-raci.md](part3/14-raci.md) |
| 15 | KPIs & Reporting Dashboard                | [part3/15-kpis.md](part3/15-kpis.md) |
| 16 | Reference Architectures & Tooling         | [part3/16-reference-architectures.md](part3/16-reference-architectures.md) |
| 17 | Glossary & Acronyms                       | [part3/17-glossary.md](part3/17-glossary.md) |
| 18 | Templates, Check-lists & Sample Artefacts | [part3/18-templates.md](part3/18-templates.md) |
| 19 | Appendices                                | [part3/19-appendices.md](part3/19-appendices.md) |
| 20 | Consolidated References                   | [part3/20-references.md](part3/20-references.md) |

---

## Repository Layout

```
├── front-matter/                # 01–04
├── part1/                       # 05–07 (Foundations)
├── part2/                       # 08–12 (PAREK Lifecycle)
├── part3/                       # 13–20 (Enablers & Annexes)
├── assets/                      # Pandoc headers, diagrams
├── examples/                    # Worked PAREK profiles (SME + enterprise)
├── templates/                   # CBOM / inventory / QARS / control-evidence CSV
├── scripts/                     # build-pdf.sh, setup.sh, qars_calc.py, check_repo.py
├── tests/                       # Unit tests (QARS, CBOM, RACI, matrix)
├── LICENSE                      # MIT License
└── README.md                    # You are here
```

> **Heads-up**  Each Markdown file starts with YAML front-matter (title, authors, revision date) so we can auto-populate Document Control tables.

---

## Examples

End-to-end **SME/municipality** and **enterprise** narratives (lightweight CSV + `qars_calc.py` vs full programme stack): [examples/worked-example.md](examples/worked-example.md).

---

## Quick Start

```bash
# Clone
$ git clone https://github.com/Grigaliunas/parek-framework.git
$ cd parek-framework

# Install dependencies (Pandoc + filters)
$ ./scripts/setup.sh

# Build the handbook as a single PDF
$ ./scripts/build-pdf.sh
# → output/parek-handbook.pdf

# Score a sample asset with the canonical QARS formula
$ ./scripts/qars_calc.py score \
    --shelf-life 10 --migration 2 \
    --sensitivity 0.5 --exposure 0.5 --compliance 0.2
```

Interactive calculators, bilingual guidance and downloadable templates are also available on [pqc.lt](https://www.pqc.lt/) / [pqc.lt/en](https://www.pqc.lt/en/).

---

## Contributing

1. **Fork** the repo & create a branch: `git checkout -b section-08-typos`.
2. **Edit the Markdown file** in question.
3. **Run** `python3 -m unittest discover -s tests -v` and `python3 scripts/check_repo.py` (and validate any CBOM JSON you touch) before pushing.
4. **Submit a Pull Request** referencing the issue number (if any).

Match existing chapter tone, keep citation IDs in `[ID]` form mapped to `part3/20-references.md`, and prefer ASCII hyphens in paths and code samples.

---

## License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

## Acknowledgements

- EU NCC Quantum Working Group for roadmap alignment.
- TNO & ENISA for open-source threat models.
- The wider open-quantum-safe community.
- KTU Cyber Security Centre of Excellence (CSCE)
