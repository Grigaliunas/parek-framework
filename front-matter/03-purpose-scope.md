---
title: "3 Purpose, Scope & Audience"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
---

# 3 Purpose, Scope & Audience

> **Purpose of this section** — clarify *why* the handbook exists, *what* systems and data it covers and *who* should read and apply its guidance.

## 3.1 Purpose

The *PAREK Framework Handbook* establishes a common, evidence-based approach for migrating an organisation's cryptography to post-quantum algorithms in alignment with EU regulatory timelines, NIST FIPS standards and Lithuanian national obligations. It consolidates policies, processes and technical playbooks into a single authoritative source. In Lithuania it is intended as a practitioner companion to the KAM/NKSC PQC transition guidelines `[LT-PQC-GUIDELINES, LT-CRYPTO-INVENTORY-GAIRES]`.

## 3.2 Scope

PAREK covers every cryptographic asset that an organisation owns, operates, integrates or consumes — *regardless* of whether the cryptography is exposed (e.g., TLS) or embedded (e.g., firmware signatures).

| Domain                | In scope? | Notes |
| --------------------- | --------- | ----- |
| Production apps       | ✔        | All customer-facing and back-office apps. |
| Dev/test envs         | ✔        | CI/CD pipelines, test data masks. |
| OT / ICS networks     | ✔        | Mandatory inventory; migration sequenced after risk assessment due to long lifecycle (5–15 years per `[LT-PQC-GUIDELINES, §3.2.6]`). |
| Third-party SaaS      | ✔        | Subject to CBOM/contract clauses (§13). |
| Legacy mainframe      | ✔        | Migration feasibility documented; hybrid wrapping (§11) used where in-place upgrade is infeasible. |
| IoT / embedded devices| ✔        | Firmware-signing pipeline migrates to ML-DSA or SLH-DSA per `[NIST-FIPS-205, ABDULRAHMAN-2025]`. |

## 3.3 Audience

**Primary readers**

- Executive sponsors (CIO, CISO, CRO) — governance & budget
- Security architects / cryptographers — technical standards
- Product & dev-ops teams — implementation guidance
- Procurement & legal — supplier clauses, contract annexes
- Regulators & auditors — compliance evidence (NIS2 supervisors, NKSC for Lithuanian essential/important entities)

**Secondary readers**

- Vendors, open-source maintainers, academic reviewers.

## 3.4 Out of scope

- Operational runbooks for individual products (kept in the relevant team repositories).
- Incident response procedures unrelated to cryptographic failures (handled by the broader CSIRT playbook).
- Quantum-key-distribution (QKD) deployments are referenced but not specified here; they are treated as a complement to PQC, not a replacement, consistent with `[ENISA-PQC-2025, AZARDERAKHSH-2025, TOSHIBA-PQC-BRIDGE-2026]`.
