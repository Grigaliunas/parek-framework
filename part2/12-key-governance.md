---
title: "12 K – Key-Governance & Continuous Improvement"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 12 K – Key-Governance & Continuous Improvement

> **Purpose of this chapter** — define how EU- and Lithuania-based organisations maintain crypto-agility, monitor PQC compliance and sustain supplier accountability after initial migrations are complete. Governance mechanisms align with **NIS2** `[EU-NIS2]`, **DORA** `[EU-DORA]`, **GDPR** `[EU-GDPR]`, the **Cyber Resilience Act (CRA)** `[EU-CRA]`, **eIDAS 2** `[EU-EIDAS-2]`, ENISA `[ENISA-PQC-2025]`, the Lithuanian Cyber Security Law `[LT-CSL]` and the KAM/NKSC PQC regime `[LT-PQC-GUIDELINES]`, `[LT-GOV-RES-185]`.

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
3. **Algorithm Deprecation Procedure (ADP-03)** — triggers, timelines and communication templates aligned with the **NIST accelerated algorithm-transition schedule** `[NIST-ALG-TRANSITION-2026]` for US federal alignment; **EU and LT binding milestones** remain `[LT-GOV-RES-185]`, `[LT-PQC-GUIDELINES]`, and NIS2/CRA obligations (not superseded by NIST dates).
4. **Supplier Cryptography Policy (SCP-04)** — references §13 PQC Annex; aligns with CRA Annex I and the *PQC-ready* principle from `[LT-PQC-GUIDELINES, §3.2.6]`.

Policies are version-controlled in Git (`/policy/*`) and published to the intranet Confluence space `PQC/Policies`.

## 12.4 Metrics & KPIs

| KPI ID | Metric                                           | Target | Reg. linkage |
| ------ | ------------------------------------------------ | ------ | ------------ |
| **P-1** | % Assets with valid CBOM (catalogue; §15)        | ≥ 98 % | CRA Art. 13/Annex I (SBOM); CBOM = PAREK extension |
| **K-1** | Unsupported algorithm instances detected         | 0      | NIS2 Art. 21 `[EU-NIS2]` |
| **K-2** | Mean Time to Remediate Crypto (MTTR-C) — high-risk | ≤ 30 days; ≤ 90 days medium | DORA RTS `[EU-DORA]` |
| **SC-1** | % Suppliers with on-time CBOM and attestation    | ≥ 95 % | CRA Art. 13–14 `[EU-CRA]` |
| **K-5** | Annual crypto penetration test coverage          | 100 % Tier-1, 80 % Tier-2 | EBA ICT guidelines |
| **LT-1** | % LT essential systems with current LT inventory | 100 % by 2027-05-01 | `[LT-GOV-RES-185]` |
| **LT-2** | % LT high-risk systems running PQC/hybrid        | 100 % by 2031-01-01 | `[LT-GOV-RES-185]` |
| **LT-3** | % LT systems on PQC-only                         | 100 % by 2036-01-01 | `[LT-GOV-RES-185]` |

All KPIs surface in Grafana dashboard `PQC › Governance › EU+LT Metrics` and feed quarterly NIS2 / NKSC reports.

## 12.5 Continuous CBOM scanning

Apply the **tiered cadence** in §8.7 (critical/Tier-1 internet-facing: hourly; high/essential: nightly; standard estate: weekly; full re-lock ≤ 36 months). A **CBOM Delta Scanner** (Rust microservice or equivalent) compares each tier against the last approved baseline and flags:

- **Additions** — new algorithms or keys not in policy.
- **Deletions** — removed assets (possible shadow IT).
- **Parameter drift** — changed key size or version.

Alerts integrate with ServiceNow (CIRF module). False positives must be closed within 72 h. All deltas export to `assets/reports/cbom-delta-YYYY-MM-DD.csv` for audit evidence.

**CRA note:** Annex I machine-readable **SBOM** obligations under `[EU-CRA]` cover software composition broadly; a **CBOM** is the cryptography-specific bill of materials (CycloneDX `cryptographic-asset` / `cryptoProperties`, §8). Maintain both where the product is in CRA scope — SBOM for deliverable inventory, CBOM for algorithm/key governance and PAREK KPI **P-1** (coverage).

## 12.6 Algorithm lifecycle management

### 12.6.1 Evaluation pipeline

1. **Research → Intake** — CGO tracks NIST, ETSI, CEN/CENELEC, KAM and NKSC outputs.
2. **Lab benchmark** — CRB benchmarks latency, CPU, memory and side-channel resistance on reference workloads `[TOSUN-2025, NI-2025]`.
3. **Security review** — external academic peer review.
4. **Pilot flag** — enable new algorithm behind a feature flag for selected services.
5. **Policy update** — if successful, CP-01 revision published.

### 12.6.2 Deprecation stages (aligned with NIST accelerated schedule)

Map internal stages to `[NIST-ALG-TRANSITION-2026]` for federal-facing systems; LT/EU entities still enforce `[LT-GOV-RES-185]` dates in parallel.

| Stage          | Marker                                | NIST accelerated reference (US federal) |
| -------------- | ------------------------------------- | --------------------------------------- |
| **Proposed**   | New candidate algorithm in ETSI/NIST draft | At publication |
| **Approved**   | Added to CP-01                        | + 6 months (organisational) |
| **Mandatory**  | Required for all new deployments      | + 18 months (organisational) |
| **Deprecated** | No new deployments of legacy scheme   | ECC **< 384** bit: **now**; RSA and ECC **≥ 384** bit: after **2028-12-31** |
| **Forbidden / Disallowed** | Legacy classical PK banned except approved hybrids | ECC **< 384** disallowed after **2027-12-31**; general classical PK disallowance after **2032-12-31**; **approved composite / hybrid** schemes permitted per NIST during transition |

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

- **From Stage E** — deployment telemetry populates **E-1** / **E-2** and informs **K-1** / **K-2**.
- **From Stage P** — CBOM coverage feeds **P-1**.
- **To Stage P** — CBOM deltas feed new asset discovery.
- **To Stage R** — maturity scores influence roadmap reprioritisation.
- **With Stage A** — incident metrics adjust Exposure Surface Index for QARS re-runs.

## 12.10 Future EU and Lithuanian developments

- The **EU Digital Identity Wallet** under eIDAS 2 (`[EU-EIDAS-2]`) will require PQC-capable Qualified Electronic Signatures rolling out 2026–2027.
- The **CRA delegated and implementing acts** (2026–2027) will sharpen machine-readable disclosure obligations — distinguish **SBOM** (product composition) from **CBOM** (cryptographic assets) in supplier attestations.
- The **NIS-CG PQC roadmap** will be revised annually `[NIS-CG-PQC-ROADMAP]`.
- The **KAM PQC guidelines** are explicitly described as a *first edition* and will be updated as standards evolve `[LT-PQC-GUIDELINES]`.

## 12.11 References

This chapter cites: `[EU-NIS2]`, `[EU-DORA]`, `[EU-CRA]`, `[EU-EIDAS-2]`, `[EU-GDPR]`, `[EC-REC-2024-1101]`, `[NIS-CG-PQC-ROADMAP]`, `[ENISA-PQC-2025]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-SP-800-57]`, `[NIST-CSWP-39]`, `[ETSI-TS-119-996]`, `[ISO-19790]`, `[LT-CSL]`, `[LT-PQC-GUIDELINES]`, `[LT-GOV-RES-185]`, `[NI-2025]`, `[TOSUN-2025]`. Full entries in §20.