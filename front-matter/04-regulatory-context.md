---
title: "4 Regulatory & Strategic Context"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 4 Regulatory & Strategic Context

> **Purpose of this section** — map the EU directives, Lithuanian national law and international standards that drive the post-quantum transition, and explain how the PAREK Framework satisfies these external obligations.

## 4.1 EU regulatory landscape

| Instrument | Status (as of 2026-05-03) | Relevance to PAREK |
| ---------- | ------------------------- | ------------------ |
| **NIS2 Directive — (EU) 2022/2555** `[EU-NIS2]` | In force; transposed across EU. | Imposes risk-management measures, cryptographic protection (Art. 21) and incident reporting on essential/important entities; supervisory authority for Lithuania is the NKSC. |
| **DORA — Regulation (EU) 2022/2554** `[EU-DORA]` | Applicable since 2025-01-17. | Mandates ICT risk management for the financial sector, including cryptographic algorithm resilience. |
| **Cyber Resilience Act — Regulation (EU) 2024/2847** `[EU-CRA]` | Adopted 2024-10-23; full requirements apply in 2027. | Mandatory cybersecurity for products with digital elements; obliges machine-readable vulnerability and SBOM/CBOM information. |
| **eIDAS 2 — Regulation (EU) 2024/1183** `[EU-EIDAS-2]` | In force; European Digital Identity Wallet rolling out 2026–2027. | Pushes quantum-resistant Qualified Electronic Signatures and trust services; Qualified Trust Service Providers (QTSPs) must demonstrate PQC readiness. |
| **GDPR — Regulation (EU) 2016/679** `[EU-GDPR]` | In force. | Art. 32 "state-of-the-art" encryption obligation will be interpreted against PQC norms once published. |
| **Commission Recommendation (EU) 2024/1101** `[EC-REC-2024-1101]` | Adopted 2024-04-11. | Establishes a Coordinated Implementation Roadmap for the EU PQC transition. |
| **NIS Cooperation Group — PQC Roadmap** `[NIS-CG-PQC-ROADMAP]` | Published 2025-06-11. | Sets risk-based milestones — first steps 2026, high-risk by 2030, medium-risk by 2035; quantum-safe defaults by 2030. |
| **ProtectEU — Internal Security Strategy** `[EU-PROTECTEU]` | Presented 2025-04-01. | Names PQC deployment as a foundational measure for digital sovereignty and citizen protection. |
| **ENISA — PQC: Current State and Quantum Mitigation** `[ENISA-PQC-2025]` | Periodically updated. | Authoritative EU technical reference; complements NIST/ETSI guidance. |

### 4.1.1 EU PQC milestones (NIS-CG roadmap, risk-tiered)

- **By 31 December 2026** — Member States publish national PQC transition roadmaps; entities draw up cryptographic inventories, supply-chain dependency maps and start pilots in medium-/high-risk use cases.
- **By 31 December 2030** — high-risk use cases (incl. critical financial services) migrated to PQC; quantum-safe software enabled by default.
- **By 31 December 2035** — medium-risk migration complete; low-risk migration "as much as possible".

## 4.2 Lithuanian regulatory landscape

| Instrument | Status (as of 2026-05-03) | Relevance to PAREK |
| ---------- | ------------------------- | ------------------ |
| **Republic of Lithuania Law on Cyber Security (Law No XII-1428)** `[LT-CSL]` | Amended for NIS2 transposition; in force 2024-10-18. | Imposes risk-based organisational and technical security measures on essential/important entities; cryptography is explicitly named as a core control. |
| **Government implementing Resolution** `[LT-CSL-IMPLEMENTING-RES]` | In force 2024-11-12. | Defines technical and organisational requirements, incident reporting and risk-management duties. |
| **Government PQC transition decision** `[LT-PQC-DECISION]` | Approved 2026 (Q1). | Sets binding national PQC milestones. |
| **KAM PQC Transition Guidelines** `[LT-PQC-GUIDELINES]` | Issued 2026-02-17 (38 pp). | Operational framework: preparatory phase → tests & trials → phased deployment → monitoring. Annex 1 defines a five-criterion *high quantum-risk* questionnaire (criteria 55.4.1–55.4.5). |
| **KAM Cryptography Inventory Guidelines** `[LT-CRYPTO-INVENTORY-GAIRES]` | Issued 2026-02-17 (20 pp). | Mandatory taxonomy and methodology for cryptographic asset inventory; bundled Excel template `[LT-CRYPTO-INVENTORY-FORM]`. |
| **EU Joint Statement on PQC (NKSC + KAM among 18 signatories)** `[EU-JOINT-PQC-2024]` | Signed 2024-11-27. | Politically binds Lithuania to the "no later than 2030" transition target. |

### 4.2.1 Lithuanian PQC milestones

| Deadline | Obligation | Source |
|----------|------------|--------|
| **2027-05-01** | Essential cybersecurity subjects must complete a cryptography inventory, identify high-risk systems and prepare a PQC deployment plan. | `[LT-PQC-GUIDELINES, §3.2]` |
| **Recurring (≤ 36 months)** | Repeat the cryptography inventory at least once every three years. | `[LT-CRYPTO-INVENTORY-GAIRES]` |
| **2031-01-01** | Essential subjects deploy PQC or hybrid solutions in **high-risk** systems. | `[LT-PQC-GUIDELINES]` |
| **2036-01-01** | All cybersecurity subjects use **PQC-only**; quantum-vulnerable algorithms must be removed. | `[LT-PQC-GUIDELINES]` |

### 4.2.2 Lithuanian "high quantum-risk" criteria (Annex 1, criteria 55.4.1–55.4.5)

A system is classified as **high quantum-risk** if at least one of the following holds `[LT-PQC-GUIDELINES, Annex 1]`:

1. Failure or data loss would prevent the cybersecurity subject from continuing its essential functions.
2. Failure, unauthorised access, disclosure, alteration or loss would harm Lithuanian national security, public security, or the functions of state institutions.
3. Failure or data-protection breach would create legal liability (incl. GDPR fines, contractual penalties or IP loss).
4. Confidentiality of processed/stored data must be assured for **≥ 10 years** by law or contract.
5. PQC deployment, due to network/architectural/compatibility constraints, would take **> 8 years**.

### 4.2.3 Supervisory bodies

- **Coordinator** — Krašto apsaugos ministerija (KAM, Ministry of National Defence). Contact: `pqc@kam.lt` `[LT-KAM-PQC-PORTAL]`.
- **Supervisor** — Nacionalinis kibernetinio saugumo centras prie KAM (NKSC, National Cyber Security Centre). Notified ~1,443 essential/important entities by 17 April 2025 `[LT-NKSC]`.

## 4.3 International standards baseline

| Standard | Status | Role in PAREK |
|----------|--------|---------------|
| **NIST FIPS 203 (ML-KEM)** `[NIST-FIPS-203]` | Final, 2024-08-13. | Default KEM. |
| **NIST FIPS 204 (ML-DSA)** `[NIST-FIPS-204]` | Final, 2024-08-13. | Default lattice signature. |
| **NIST FIPS 205 (SLH-DSA)** `[NIST-FIPS-205]` | Final, 2024-08-13. | Stateless hash-based signature for long-life artefacts. |
| **NIST FIPS 206 (FN-DSA / Falcon)** `[NIST-FIPS-206-DRAFT]` | Initial public draft submitted 2025-08-28; final expected late 2026 / early 2027. | Compact signatures (root/intermediate CA, low-bandwidth contexts). |
| **NIST IR 8547 — Transition to PQC standards** `[NIST-IR-8547]` | Initial public draft. | Drives the *deprecated* (2030) → *disallowed* (2035) deprecation path used in PAREK §6 and §10. |
| **NIST SP 800-227 — Recommendations for KEMs** `[NIST-SP-800-227]` | Public-comment period closed 2025-03-07. | Reference for KEM usage profiles. |
| **NIST CSWP 39 — Cryptographic Agility** `[NIST-CSWP-39]` | 2nd public draft, July 2025. | Anchors PAREK's crypto-agility design principle (§6, §16). |
| **NIST SP 1800-38B/C — Migration to PQC** `[NIST-SP-1800-38B, NIST-SP-1800-38C]` | Final. | Practical migration interop, performance and discovery references. |
| **NIST SP 800-208** `[NIST-SP-800-208]` | Final, 2020. | Stateful hash-based signatures (LMS/XMSS) for stateful firmware. |
| **NIST SP 800-57** `[NIST-SP-800-57]` | Rev. 5. | Key-management lifecycle baseline. |
| **NSA CNSA 2.0** `[NSA-CNSA-2.0]` | Updated 2024–2025. | US government baseline; useful when contracting with US-aligned entities. |
| **ETSI TR 103 619** `[ETSI-TR-103-619]` | Final. | Migration strategies for quantum-safe schemes. |
| **ETSI TR 104 016 V1.1.1 — Quantum-Safe Cryptography Repeatable Framework** `[ETSI-TR-104-016]` | 2025. | Repeatable migration framework directly mapped to PAREK lifecycle. |
| **ETSI TS 119 996** `[ETSI-TS-119-996]` | Stable. | Algorithm-agility guidance for trust services. |
| **ISO/IEC 27002:2022** `[ISO-27002]` | In force. | Cryptography control baseline. |
| **CycloneDX 1.6** `[CycloneDX-1.6]` | Final, 2024. | CBOM machine-readable schema. |
| **TNO PQC Migration Handbook (2nd ed.)** `[TNO-PQC-HANDBOOK-2]` | 2024. | Practical migration playbook. |

## 4.4 Strategic alignment

For Lithuanian organisations, PAREK simultaneously satisfies:

- **Article 21 NIS2** technical and organisational measures (cryptography is one of ten enumerated measure types) `[EU-NIS2]`.
- **Article 9 DORA** ICT-security tools and policies for financial entities `[EU-DORA]`.
- **CRA Articles 13–14 and Annex I** "state-of-the-art" cryptographic security and SBOM disclosure for products with digital elements `[EU-CRA]`.
- **eIDAS 2** PQC-capable QES and QTSP obligations `[EU-EIDAS-2]`.
- **GDPR Article 32** state-of-the-art protection of personal data `[EU-GDPR]`.
- **Lithuanian Cyber Security Law (XII-1428)** risk-management measures, with cryptography as an explicit control `[LT-CSL]`.
- **KAM/NKSC PQC milestones** (2027-05-01 / 2031-01-01 / 2036-01-01) `[LT-PQC-GUIDELINES]`.

## 4.5 What changes for the organisation

1. **Boards** must record management oversight of cryptographic risk under NIS2 Art. 20; PQC is now an explicit agenda item.
2. **Procurement** must enforce the *PQC-ready* clause defined by KAM (`[LT-PQC-GUIDELINES, §3.2.6]`) — see §13.
3. **Suppliers** must provide CBOMs, hybrid-mode roadmaps and crypto-agility evidence.
4. **Audit** must collect evidence against KPIs in §15 and against the Lithuanian high-risk criteria (§9).

## 4.6 Forward-looking watch list

- Final FIPS 206 (FN-DSA) publication, expected late-2026 / early-2027 `[NIST-FIPS-206-DRAFT]`.
- HQC FIPS draft (KEM backup), expected ~2026 `[NIST-IR-8545]`.
- CRA delegated and implementing acts on machine-readable disclosure (2026–2027) `[EU-CRA]`.
- NIS-CG roadmap revisions (annual updates expected).
- Lithuanian secondary legislation operationalising the KAM PQC guidelines.
