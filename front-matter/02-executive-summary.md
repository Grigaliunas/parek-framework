---
title: "2 Executive Summary"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 2 Executive Summary

> **Purpose of this section** — give senior stakeholders a concise, non-technical overview of the quantum-threat context, the PAREK Framework's objectives and the high-level roadmap that anchors the rest of the handbook. The text targets board members, regulators and project sponsors.

## 2.1 Why act now

The advent of **cryptographically relevant quantum computers (CRQC)** will eventually break RSA, ECDH, ECDSA and EdDSA. Long-lived confidential data is *already* exposed through **harvest-now-decrypt-later** (HNDL) attacks: telemetry collected today can be decrypted decades from now `[KAGAI-2025, BLANCO-ROMERO-2026, MASCELLI-2025]`. To preserve digital sovereignty and meet EU and Lithuanian mandates, organisations must transition to **post-quantum cryptography (PQC)** well before any CRQC capability becomes generally available.

## 2.2 Standardisation has converged

NIST has finalised three FIPS standards `[NIST-FIPS-203, NIST-FIPS-204, NIST-FIPS-205]`:

- **FIPS 203 — ML-KEM** (lattice KEM, formerly CRYSTALS-Kyber)
- **FIPS 204 — ML-DSA** (lattice signatures, formerly CRYSTALS-Dilithium)
- **FIPS 205 — SLH-DSA** (stateless hash-based signatures, formerly SPHINCS+)

In March 2025 NIST selected **HQC** as a code-based KEM backup to ML-KEM `[NIST-IR-8545]`; the **FIPS 206 draft (FN-DSA / Falcon)** was submitted for public review in August 2025 `[NIST-FIPS-206-DRAFT]`. NIST IR 8547 sets a phased deprecation path: classical public-key schemes become **"deprecated"** from 2030 and **"disallowed"** from 2035 `[NIST-IR-8547]`.

## 2.3 The PAREK lifecycle

The framework defines a five-stage lifecycle:

1. **P** — Post-quantum asset & algorithm inventory (CBOMs)
2. **A** — Assessment of quantum risk (QARS scoring)
3. **R** — Road-mapping & readiness planning
4. **E** — Execution & migration (hybrid first, PQ-only later)
5. **K** — Key-governance & continuous improvement

PAREK aligns with the **EU Coordinated Implementation Roadmap** issued by the NIS Cooperation Group on 11 June 2025 `[NIS-CG-PQC-ROADMAP, EC-REC-2024-1101]`:

- **By end-2026** — national PQC strategies, stakeholder engagement, cryptographic inventories, pilots in medium- and high-risk use cases.
- **By end-2030** — high-risk systems (incl. critical financial services) migrated to PQC; quantum-safe defaults for new software.
- **By end-2035** — medium-risk systems migrated; low-risk completed as far as practical.

For Lithuania the milestones are concrete and earlier in some areas `[LT-PQC-GUIDELINES, LT-KAM-PQC-PORTAL]`:

- **By 2027-05-01** — every essential cybersecurity subject completes a cryptography inventory, identifies high-risk systems and produces a PQC deployment plan; inventory audits repeat at least every three years.
- **By 2031-01-01** — PQC or hybrid solutions deployed in high-risk systems.
- **By 2036-01-01** — all cybersecurity-subject systems run **PQC-only**; legacy quantum-vulnerable algorithms are removed.

## 2.4 Three pillars of successful adoption

1. **Comprehensive discovery** of cryptographic assets through automated CBOMs (CycloneDX 1.6) covering software, firmware, hardware modules and supplier deliverables `[CycloneDX-1.6, NIST-SP-1800-38C]`.
2. **Risk-based prioritisation** using the **Quantum-Adjusted Risk Score (QARS)** layered on the Lithuanian "high-risk system" criteria (see §9 and `[LT-PQC-GUIDELINES, §3.2.4]`).
3. **Supplier integration** via PQC contract clauses, "PQC-ready" procurement, and machine-readable attestations linked from SBOMs to CBOMs (§13).

## 2.5 Outcome

By following PAREK an organisation will achieve **crypto-agility**, satisfy NIS2 / DORA / CRA / eIDAS 2 obligations `[EU-NIS2, EU-DORA, EU-CRA, EU-EIDAS-2]`, comply with the Lithuanian Cyber Security Law `[LT-CSL]`, and preserve stakeholder trust through the entire transition window — including the long tail when classical and post-quantum primitives must coexist via hybrid deployments.

A consolidated reference list lives in §20.
