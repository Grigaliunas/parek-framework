# PAREK Framework – EU Post-Quantum Cryptography Transition Handbook

[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25875854.svg)](https://doi.org/10.5281/zenodo.25875854)

The repository advertises this as a **Zenodo concept DOI** (all versions), not a version-specific identifier. For reproducible citation, use the exact [GitHub release tag](https://github.com/Grigaliunas/parek-framework/releases), version and commit; verify the corresponding Zenodo record before citing a version-specific DOI. Do not silently retag an existing release. The v0.4.1 snapshot retained v0.4.0 citation metadata; the next release corrects this without changing either historical tag.

Welcome to the **PAREK Framework** repository. Here you will find the full Markdown source, assets and build tooling for the *PAREK Framework: EU Post-Quantum Cryptography Transition Handbook*.

**Lietuviška santrauka praktikams →** [docs/lt/README.md](docs/lt/README.md) ([žodynėlis](docs/lt/zodynelis.md))

*Companion bilingual portal & interactive toolset →* [**https://www.pqc.lt**](https://www.pqc.lt) ([English](https://www.pqc.lt/en/))\
*How PAREK sits next to ETSI / TNO / NIST NCCoE →* [docs/positioning.md](docs/positioning.md)\
*Cite this work →* [CITATION.cff](CITATION.cff) · [references/parek-references.bib](references/parek-references.bib)\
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
├── docs/                        # Positioning note + Lithuanian summary/glossary
├── assets/                      # Pandoc headers, diagrams
├── examples/                    # Worked PAREK profiles (SME + enterprise)
├── templates/                   # CBOM / inventory / QARS / control-evidence CSV
├── references/                  # BibTeX export of §20
├── scripts/                     # PDF/HTML build, QARS, repo checks
├── tests/                       # Unit tests (QARS, CBOM, RACI, P3 adoption)
├── CITATION.cff / .zenodo.json  # Academic citation + Zenodo metadata
├── CONTRIBUTING.md / SECURITY.md / CODE_OF_CONDUCT.md
├── LICENSE                      # MIT License
└── README.md                    # You are here
```

> **Heads-up**  Each Markdown file starts with YAML front-matter (title, authors, revision date) so we can auto-populate Document Control tables.

---

## Examples

End-to-end **SME/municipality** and **enterprise** narratives (lightweight CSV + `qars_calc.py` vs full programme stack): [examples/worked-example.md](examples/worked-example.md).

---

## Quick Start

**Generated artefacts:** The tracked `output/parek-handbook.pdf` and `output/parek-handbook.tex` are earlier build snapshots, not regenerated from v0.4.2. Build the handbook PDF from the exact desired tagged source with the commands below. The release workflow packages the HTML handbook and templates directly from the tagged source; it does not generate a current PDF or TeX release asset.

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
    --sensitivity 0.5 --exposure 0.5 --compliance 0.2 \
    --lt-not-high-risk

# Build the searchable static HTML handbook (stdlib only; writes _site/)
$ python3 scripts/build_html.py
# → _site/index.html  (+ search-index.json)
```

The reference example is synthetic; it uses an explicit assessed-negative LT flag.
The Lithuanian regulation ([§55.4](https://www.e-tar.lt/rs/actualedition/aea15050a53411e8acb39f2e6db7935b/abmwGmRRQx/)) classifies applicable **systems** as high-risk if a criterion applies. The numeric 0.65 floor is a separate PAREK policy convention, not a statutory score. An asset may inherit its parent system's classification. In the CLI, `--lt-high-risk` applies that floor; `--lt-not-high-risk` records an explicit assessed negative. If neither flag is supplied, LT policy status is unknown: the legacy `qars` and `band` are provisional base results, while `qars_final` and `band_final` are null. CSV accepts the explicit `true`, `false` or `unknown` values (an absent column means unknown); a supplied invalid value is rejected. All inputs must be finite, years nonnegative, denominators positive, normalized factors within [0,1] and any custom five weights within [0,1] summing to one. Use `--weights W1 W2 W3 W4 W5` or all five optional CSV columns `w1`–`w5`.

The shared [reproducibility vectors](tests/fixtures/qars-reproducibility.json) specify canonical base and policy-floor results plus rejected invalid inputs. Use them across both PAREK and the companion site; aggregate or algorithm-adjusted inventory profiles are separate from the canonical single-score formula.

Interactive calculators, bilingual guidance and downloadable templates are also available on [pqc.lt](https://www.pqc.lt/) / [pqc.lt/en](https://www.pqc.lt/en/).

---

## Contributing

See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the full workflow. Short version:

1. **Fork** the repo & create a branch: `git checkout -b section-08-typos`.
2. **Edit the Markdown file** in question.
3. **Run** `python3 -m unittest discover -s tests -v`, `python3 scripts/check_repo.py`, and `shellcheck scripts/*.sh` (and validate any CBOM JSON you touch) before pushing. To validate the full official CycloneDX schema, install `jsonschema==4.26.0` in a development environment and run `python3 scripts/validate_cbom.py --download --schema-dir /tmp/parek-cdx-schema`; omit `--download` for pre-fetched, digest-pinned schemas.
4. **Submit a Pull Request** referencing the issue number (if any).

Match existing chapter tone, keep citation IDs in `[ID]` form mapped to `part3/20-references.md`, and prefer ASCII hyphens in paths and code samples. Security-sensitive reports: **[SECURITY.md](SECURITY.md)**.

---

## License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

## Acknowledgements

- EU NCC Quantum Working Group for roadmap alignment.
- TNO & ENISA for open-source threat models.
- The wider open-quantum-safe community.
- KTU Cyber Security Centre of Excellence (CSCE)
