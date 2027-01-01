# Changelog

## 0.4 — 2027-01-01

P2 methodology, tooling, CI, and CBOM hotfix package:

- Hotfix CycloneDX CBOM examples: `cipherSuites` objects, explicit `X25519MLKEM768`, non-self-referential SBOM BOM-Link.
- Unify **quality gates G1–G4** across §7, §8, §10, §11 (inventory readiness with urgent-asset exception; QARS sign-off for G2; production/migration readiness for G3; governance loop closure for G4).
- Reconcile **KPI IDs** with §15 (P-1, K-1, K-2, SC-1; LT-1/LT-2/LT-3); fix **A-1** zero high-risk target to **2031-01-01**.
- Introduce **tiered CBOM scanning** cadence (hourly / nightly / weekly / 36-month re-lock) in §6.4.6, §8.7, §9.4, §12.5.
- Supply-chain §13: aligned contractual milestones, hybrid classical-in-transition, distinct BOM-Link UUID, ingest security controls, formal ACM **change-control** (no auto contract refresh).
- Technical depth: ML-KEM key transport via KDF + AES-KW/AEAD; rollback risk acceptance; OpenSSL **3.5+** LTS; reference architecture TLS edge and nested-signature verification rules.
- Fix RACI rows so every artefact has exactly one **A**.
- Added `examples/worked-example.md` and `templates/control-evidence-matrix.csv`; README examples section.
- Hardened `scripts/build-pdf.sh` and `scripts/setup.sh`; added `scripts/check_repo.py` and GitHub Actions CI.
- Review follow-up: Bash 3.2-safe PDF build, Linux setup pins official Pandoc **3.1.8** with matching pandoc-crossref **v0.3.17.0** (SHA-256 verified) instead of distro Pandoc, `\fvset` Highlighting wrap without redefining the environment, and per-script `bash -n` in CI.

## 0.3 — 2027-01-01

P1 alignment and errata package:

- Adopt NIST's **2026-12-30** accelerated cryptographic algorithm transition schedule as the primary US federal timeline (superseding IR 8547 2030/2035 dates for transition status); distinguish NIST guidance from binding EU/Lithuanian law.
- Mark **FIPS 206 (FN-DSA)** as *in development*; mark **NIST SP 800-227** as final (September 2025).
- Cite **Lithuanian Government Resolution No. 185 (2026-03-25)** as the binding source for 2027-05-01 / 2031-01-01 / 2036-01-01 milestones (with NKSC 2026-12-05 reminder).
- Add **RFC 10024** hybrid TLS groups, **ECCG Agreed Cryptographic Mechanisms v3.0**, and exact **CRA** applicability dates (reporting 2026-09-11; main obligations 2027-12-11); clarify SBOM vs CBOM.
- Fix Mosca inequality example; unify **QARS** with `pqc.lt` (`scripts/qars_calc.py` + unit tests); contiguous risk bands; LT hard-floor override after base scoring.
- Fix CycloneDX examples to use `cryptographic-asset` / `cryptoProperties`; accept 1.6 and 1.7; ship `templates/cbom-example.cdx.json`.
- Honest templates/appendices status; core starters under `templates/`; README OpenPGP contact and tooling cleanup; glossary/editorial fixes (RFC 10024, DSSE, CRA, ML-KEM/ML-DSA naming).

## 0.2 — 2026-05-03

See `CHANGELOG-2026-05.md` for the revision 0.2 refresh notes.
