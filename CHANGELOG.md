# Changelog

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
