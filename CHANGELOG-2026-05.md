# PAREK Handbook — Change Log for revision 0.2 (2026-05-03)

## Summary

Refresh of the entire handbook to reflect 2025–2026 developments in PQC standards, EU regulation, the Lithuanian Cyber Security Law / KAM-NKSC PQC regime, and current peer-reviewed literature. A new consolidated bibliography (`part3/20-references.md`) replaces the per-chapter ad-hoc lists. All chapters now use bracketed citation IDs of the form `[ID]` mapped to §20.

## High-impact corrections

| Where | Old (incorrect / outdated) | New (revision 0.2) |
|-------|----------------------------|---------------------|
| §6 Methodology | "Forthcoming FIPS 206 (BIKE)" | FIPS 206 = FN-DSA (Falcon), draft submitted 2025-08-28; HQC selected March 2025 as the additional KEM `[NIST-FIPS-206-DRAFT, NIST-IR-8545]`. |
| §5 / §6 | "RFC 9399" cited for hybrid TLS KEM | RFC 9399 is unrelated (X.509 logos). Hybrid TLS is `draft-ietf-tls-hybrid-design`; the ML-KEM profile is `draft-kwiatkowski-tls-ecdhe-mlkem`, and `X25519MLKEM768` is the OpenSSL 3.5 LTS default keyshare `[IETF-DRAFT-HYBRID-TLS, IETF-DRAFT-MLKEM-TLS, OPENSSL-3.5]`. |
| §17 Glossary | eIDAS 2 cited as Regulation (EU) 2024/126 | Correct number: Regulation (EU) 2024/1183 `[EU-EIDAS-2]`. |
| §15 KPIs | Title bug: `# 15 KPIs & Reporting Dashboard" authors` | Fixed; YAML front-matter added. |
| §12 / §15 / §16 | "Forthcoming Cyber Resilience Act (CRA)" | CRA = Regulation (EU) 2024/2847, adopted 2024-10-23 `[EU-CRA]`. |
| §16 RA-PKI-EU | Algorithm naming `Dilithium2`, `Dilithium5` | Replaced with FIPS-aligned `ML-DSA-65`, `ML-DSA-87`; FN-DSA reserved for root once FIPS 206 finalises. |
| §16 RA-CODE-SIGN | `dilithium.key`, `dilithium.pub` | `ML-DSA-65` keypair via Sigstore Cosign. |
| §10 / §11 / §13 | "Kyber+ECDHE", "Dilithium" | FIPS-aligned `ML-KEM`, `ML-DSA`, `SLH-DSA`, with FN-DSA / HQC tracked separately. |

## New content

- **§4 Regulatory & Strategic Context** — full rewrite. Adds the EU Coordinated Implementation Roadmap (NIS-CG, 2025-06-11) `[NIS-CG-PQC-ROADMAP]`, ProtectEU `[EU-PROTECTEU]`, the joint EU statement of 18 cybersecurity authorities (2024-11-27) `[EU-JOINT-PQC-2024]`, and a complete Lithuanian regulatory section (Law No XII-1428, NKSC, KAM, three KAM PQC documents from Feb 2026, Government PQC decision).
- **§4.2.1 Lithuanian PQC milestones** — 2027-05-01 (inventory + plans), 2031-01-01 (hybrid/PQC in high-risk), 2036-01-01 (PQC-only).
- **§4.2.2 Lithuanian high quantum-risk criteria 55.4.1–55.4.5** — incorporated as a hard override in §9.3.1 (QARS).
- **§5 Quantum Threat Landscape** — 2025–2026 IBM milestones: Heron R2, Nighthawk, Loon, Kookaburra (2026), Cockatoo (2027), Starling (2029), Blue Jay (2033) `[IBM-LOON-2025, IBM-ROADMAP-2025]`.
- **§6 PQC Methodology** — NIST IR 8547 deprecation path: *deprecated* 2030, *disallowed* 2035 `[NIST-IR-8547]`; HQC framed as ML-KEM contingency; FN-DSA reserved for root/CA niches once FIPS 206 finalises.
- **§9 Risk Assessment** — added LT high-risk override, recalibrated `T_threat` to GRI 2025 median, integrated NKSC liaison checkpoint.
- **§10 Roadmap** — combined EU + LT milestone table, `X25519MLKEM768` made the default hybrid keyshare.
- **§11 Execution** — refreshed migration patterns (M-H-TLS uses OpenSSL 3.5 default; M-PKI-Hybrid; M-PQC-QKD-Bridge new pattern).
- **§16 Reference Architectures** — new pattern **RA-PQC-QKD-BRIDGE** based on Toshiba's 2026 PQC bridging design `[TOSHIBA-PQC-BRIDGE-2026]`.
- **§17 Glossary** — added HQC, FN-DSA, ML-KEM, ML-DSA, SLH-DSA, NKSC, KAM, NIS-CG, CRA, ProtectEU, PQC-ready procurement.
- **§19 Appendices** — added Lithuanian PQC compliance pack (Appendix K), high-risk self-assessment (Appendix L), references mirror in BibTeX (Appendix M).
- **§20 Consolidated References (NEW)** — single authoritative bibliography with bracketed citation IDs.

## Peer-reviewed publications added (all 2025–2026)

`[KHAN-2025, NI-2025, TOUFIK-2026, ABDULRAHMAN-2025, OLUSHOLA-2026, SETYOWATI-2025, AZARDERAKHSH-2025, CHHETRI-2025, KARATSIOLIS-2025, OLZAK-2026, KUNTEGOWDA-2026, JENA-2025, CAMPBELL-2025, BLANCO-ROMERO-2026, KAGAI-2025, MASCELLI-2025, TOSUN-2025, DOBIAS-2025, SHRIVASTAVA-2025]`. See §20.6 for full entries.

## Files touched

- `front-matter/01-document-control.md` — full rewrite; new v0.2 row.
- `front-matter/02-executive-summary.md` — full rewrite.
- `front-matter/03-purpose-scope.md` — full rewrite.
- `front-matter/04-regulatory-context.md` — full rewrite.
- `part1/05-quantum-threat-landscape.md` — full rewrite.
- `part1/06-pqc-methodology.md` — full rewrite.
- `part1/07-framework-overview.md` — front-matter + targeted updates.
- `part2/08-inventory.md` — full rewrite.
- `part2/09-risk-assessment.md` — full rewrite.
- `part2/10-roadmap.md` — full rewrite.
- `part2/11-execution.md` — full rewrite.
- `part2/12-key-governance.md` — full rewrite.
- `part3/13-supply-chain.md` — front-matter + milestone & references updates.
- `part3/14-raci.md` — front-matter + intro update.
- `part3/15-kpis.md` — title bug fix; KPIs K-6/K-7/K-8; references update.
- `part3/16-reference-architectures.md` — new RA-PQC-QKD-BRIDGE; OpenSSL 3.5 alignment; algorithm renaming.
- `part3/17-glossary.md` — eIDAS 2 number fix; new entries.
- `part3/18-templates.md` — refreshed planned additions; LT inventory mapping template.
- `part3/19-appendices.md` — added Appendices K, L, M.
- `part3/20-references.md` — **NEW** consolidated references file (200+ entries across 6 sections).
- `README.md` — added chapter 20 to ToC; fixed broken bullet (line 109 in v0.1).
- `CHANGELOG-2026-05.md` — **NEW** (this file).

## Verification notes

- All URLs in §20 verified on 2026-05-03.
- Algorithm naming follows current FIPS / NIST publications (ML-KEM, ML-DSA, SLH-DSA, FN-DSA, HQC) rather than legacy code names (Kyber, Dilithium, SPHINCS+, Falcon).
- Lithuanian dates and obligations cross-verified against `[LT-PQC-GUIDELINES]` Sections 3.2, 4 and Annexes 1–3.
- US CNSA 2.0 dates cross-verified against `[NSA-CNSA-2.0]`.
