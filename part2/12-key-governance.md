---
title: "12 K – Key-Governance & Continuous Improvement"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 12 K – Key-Governance & Continuous Improvement

> **Purpose of this chapter** — define how EU- and Lithuania-based organisations maintain crypto-agility, monitor PQC compliance and sustain supplier accountability after initial migrations are complete. Governance mechanisms align with **NIS2** `[EU-NIS2]`, **DORA** `[EU-DORA]`, **GDPR** `[EU-GDPR]`, the **Cyber Resilience Act (CRA)** `[EU-CRA]`, **eIDAS 2** `[EU-EIDAS-2]`, ENISA `[ENISA-PQC-2025]`, the Lithuanian Cyber Security Law `[LT-CSL]` and the KAM/NKSC PQC regime `[LT-PQC-GUIDELINES]`.

## 12.1 Governance objectives

1. **Assurance** — demonstrate to supervisory authorities (NIS Cooperation Group, ECB-SSM, EBA, NKSC for Lithuania) that PQC controls remain effective.
2. **Transparency** — provide board-level and regulator-level dashboards for cryptographic health.
3. **Continuous agility** — support hot-swaps to new PQC algorithms (e.g., ML-KEM-768 → ML-KEM-1024, addition of FN-DSA, fall-back to HQC) without business disruption.
4. **Incident resilience** — detect, triage and remediate crypto failures within predefined Mean Time to Remediate Crypto (MTTR-C) targets.

## 12.2 Organisational structure

| Body                                | Frequency | Mandate                                                          | EU/LT reference |
| ----------------------------------- | --------- | ---------------------------------------------------------------- | -------------- |
| **PAREK Steering Committee**        | Quarterly | Approve metrics, budget, policy updates                          | NIS2 Art. 20 (management oversight) `[EU-NIS2]` |
| **Crypto Governance Office (CGO)**  | Monthly   | Operate dashboards, coordinate audits, own algorithm policy      | ENISA good practice `[ENISA-PQC-2025]` |
| **Crypto Review Board (CRB)**       | Ad hoc    | Assess new algorithms/parameters, sanction emergency swaps       | ETSI TS 119 996 `[ETSI-TS-119-996]` |
| **Supplier Cryptography Board (SCB)**| Quarterly | Review Tier-1 supplier attestation and CBOM status               | CRA Art. 13–14 supplier obligations `[EU-CRA]` |
| **NKSC liaison cell** (LT entities) | Quarterly | Submit national PQC plan progress; report incidents              | `[LT-CSL, LT-PQC-GUIDELINES]` |

Role mappings live in `part3/14-raci.md`.

## 12.3 Policy stack

1. **Cryptographic Policy (CP-01)** — lists approved algorithms, key lengths and protocols (ML-KEM, ML-DSA, SLH-DSA; FN-DSA from FIPS 206 finalisation; HQC reserved as KEM contingency); revision every 6 months.
2. **Key Management Standard (KMS-EU-02)** — describes lifecycle (generation, storage in EU-resident QTSP HSMs, rotation, destruction) anchored in `[NIST-SP-800-57, ISO-19790]`.
3. **Algorithm Deprecation Procedure (ADP-03)** — triggers, timelines and communication templates aligned with NIST IR 8547 *deprecated* (2030) and *disallowed* (2035) phases `[NIST-IR-8547]`.
4. **Supplier Cryptography Policy (SCP-04)** — references §13 PQC Annex; aligns with CRA Annex I and the *PQC-ready* principle from `[LT-PQC-GUIDELINES, §3.2.6]`.

Policies are version-controlled in Git (`/policy/*`) and published to the intranet Confluence space `PQC/Policies`.

## 12.4 Metrics & KPIs

| KPI ID | Metric                                           | Target | Reg. linkage |
| ------ | ------------------------------------------------ | ------ | ------------ |
| **K-1** | % Assets with valid CBOM (< 24 h old)            | ≥ 98 % | CRA Art. 13/Annex I `[EU-CRA]` |
| **K-2** | Unsupported algorithm instances detected         | 0      | NIS2 Art. 21 `[EU-NIS2]` |
| **K-3** | Mean Time to Remediate Crypto (MTTR-C)           | ≤ 30 days high-risk; ≤ 90 days medium | DORA RTS `[EU-DORA]` |
| **K-4** | % Supplier attestations received on time         | ≥ 95 % | CRA Art. 13–14 `[EU-CRA]` |
| **K-5** | Annual crypto penetration test coverage          | 100 % Tier-1, 80 % Tier-2 | EBA ICT guidelines |
| **K-6** | % LT essential systems with current LT inventory | 100 % by 2027-05-01 | `[LT-PQC-GUIDELINES]` |
| **K-7** | % LT high-risk systems running PQC/hybrid        | 100 % by 2031-01-01 | `[LT-PQC-GUIDELINES]` |
| **K-8** | % LT systems on PQC-only                         | 100 % by 2036-01-01 | `[LT-PQC-GUIDELINES]` |

All KPIs surface in Grafana dashboard `PQC › Governance › EU+LT Metrics` and feed quarterly NIS2 / NKSC reports.

## 12.5 Continuous CBOM scanning

A **CBOM Delta Scanner** (Rust microservice) polls the CBOM graph database hourly, compares it with the last approved baseline and flags:

- **Additions** — new algorithms or keys not in policy.
- **Deletions** — removed assets (possible shadow IT).
- **Parameter drift** — changed key size or version.

Alerts integrate with ServiceNow (CIRF module). False positives must be closed within 72 h. All deltas export to `assets/reports/cbom-delta-YYYY-MM-DD.csv` for audit evidence.

## 12.6 Algorithm lifecycle management

### 12.6.1 Evaluation pipeline

1. **Research → Intake** — CGO tracks NIST, ETSI, CEN/CENELEC, KAM and NKSC outputs.
2. **Lab benchmark** — CRB benchmarks latency, CPU, memory and side-channel resistance on reference workloads `[TOSUN-2025, NI-2025]`.
3. **Security review** — external academic peer review.
4. **Pilot flag** — enable new algorithm behind a feature flag for selected services.
5. **Policy update** — if successful, CP-01 revision published.

### 12.6.2 Deprecation stages (aligned with NIST IR 8547)

| Stage          | Marker                                | Timeline relative to NIST status |
| -------------- | ------------------------------------- | -------------------------------- |
| **Proposed**   | New candidate algorithm in ETSI/NIST draft | At publication |
| **Approved**   | Added to CP-01                        | + 6 months |
| **Mandatory**  | Required for all new deployments      | + 18 months |
| **Deprecated** | Use only in legacy contexts; no new deployments | NIST *deprecated* (2030) |
| **Forbidden / Disallowed** | Outgoing algorithm banned              | NIST *disallowed* (2035) |

Communication packs go via email and intranet; affected product owners get auto-generated tickets.

## 12.7 Incident response & reporting

Crypto incidents are handled under the EU NIS2 / Lithuanian incident framework:

1. **Detection** — SOC rule `unsupported_ciphersuite` fires.
2. **Initial report** — Incident Response Team logs case in TheHive; **early warning to NKSC within 24 h**, full notification within 72 h `[LT-CSL, EU-NIS2]`.
3. **Containment** — activate rollback script or key rotation.
4. **Eradication** — remove bad certs, patch firmware.
5. **Post-incident report** — deliver ENISA-template report to the competent authority.
6. **Lessons-learned review** — CRB updates ADP-03 or KMS-EU-02.

All steps are timestamped; evidence archived in EU datacentres (GDPR-compliant).

## 12.8 Audit & assurance

- **Internal audit** — annual review aligned with ISAE 3402, reports to Audit Committee.
- **External audit** — Big 4 or qualified auditor validates KPIs, CBOM process, compliance with CRA, NIS2 and the LT Cyber Security Law.
- **Regulator review** — ECB-SSM may request additional evidence for systemically important banks; DORA mandates ICT third-party risk audits; NKSC may inspect LT essential entities.

Audit findings tracked in Jira project `AUDIT-PQC`; remediation owned by CGO.

## 12.9 Integration with other PAREK stages

- **From Stage E** — deployment telemetry populates KPIs K-1 to K-3.
- **To Stage P** — CBOM deltas feed new asset discovery.
- **To Stage R** — maturity scores influence roadmap reprioritisation.
- **With Stage A** — incident metrics adjust Exposure Surface Index for QARS re-runs.

## 12.10 Future EU and Lithuanian developments

- The **EU Digital Identity Wallet** under eIDAS 2 (`[EU-EIDAS-2]`) will require PQC-capable Qualified Electronic Signatures rolling out 2026–2027.
- The **CRA delegated and implementing acts** (2026–2027) will sharpen machine-readable disclosure obligations relevant to CBOM exchange.
- The **NIS-CG PQC roadmap** will be revised annually `[NIS-CG-PQC-ROADMAP]`.
- The **KAM PQC guidelines** are explicitly described as a *first edition* and will be updated as standards evolve `[LT-PQC-GUIDELINES]`.

## 12.11 References

This chapter cites: `[EU-NIS2]`, `[EU-DORA]`, `[EU-CRA]`, `[EU-EIDAS-2]`, `[EU-GDPR]`, `[EC-REC-2024-1101]`, `[NIS-CG-PQC-ROADMAP]`, `[ENISA-PQC-2025]`, `[NIST-IR-8547]`, `[NIST-SP-800-57]`, `[NIST-CSWP-39]`, `[ETSI-TS-119-996]`, `[ISO-19790]`, `[LT-CSL]`, `[LT-PQC-GUIDELINES]`, `[NI-2025]`, `[TOSUN-2025]`. Full entries in §20.
