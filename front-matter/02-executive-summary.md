---
title: "2 Executive Summary"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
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

In March 2025 NIST selected **HQC** as a code-based KEM backup to ML-KEM `[NIST-IR-8545]`; **FIPS 206 (FN-DSA / Falcon)** remains *in development* per NIST's PQC standardisation programme `[NIST-FIPS-206-DRAFT]`. NIST **SP 800-227** (Recommendations for KEMs) was published as a **final** document in September 2025 `[NIST-SP-800-227]`.

For **US federal** transition planning, NIST's **accelerated cryptographic algorithm transition schedule** announced **2026-12-30** `[NIST-ALG-TRANSITION-2026]` (https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) supersedes NIST IR 8547 for deprecation and disallowance *dates* (IR 8547 remains useful background but is no longer the primary schedule reference):

- ECC with keys **< 384 bits** (including P-256 and Ed25519) are **deprecated now** and **disallowed for new use after 2027-12-31**, with limited exceptions for legacy verify/recompute scenarios.
- **RSA** and elliptic curves **≥ 384 bits** are scheduled for deprecation after **2028-12-31**, with broader disallowance planned after **2032-12-31**.
- Classical public-key algorithms may still be used as **one input** to approved **composite or hybrid** key-establishment schemes during the transition.

These NIST timelines apply to US federal policy and inform industry practice; they are **distinct from binding EU and Lithuanian legal obligations** described in §4.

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

For Lithuania, **binding milestones** stem from **Government Resolution No. 185 (2026-03-25)** `[LT-GOV-RES-185]`, with operational detail in KAM/NKSC guidelines and an NKSC reminder issued 2026-12-05 `[LT-NKSC-PQC-2026-12]`:

- **By 2027-05-01** — every essential cybersecurity subject completes a cryptography inventory, identifies high-risk systems and produces a PQC deployment plan; inventory audits repeat at least every three years.
- **By 2031-01-01** — PQC or hybrid solutions deployed in high-risk systems.
- **By 2036-01-01** — all cybersecurity-subject systems run **PQC-only**; legacy quantum-vulnerable algorithms are removed.

## 2.4 Three pillars of successful adoption

1. **Comprehensive discovery** of cryptographic assets through automated CBOMs (CycloneDX 1.6 or 1.7, component type `cryptographic-asset`) covering software, firmware, hardware modules and supplier deliverables `[CycloneDX-1.6, CycloneDX-1.7, NIST-SP-1800-38C]`.
2. **Risk-based prioritisation** using the **Quantum-Adjusted Risk Score (QARS)** layered on the Lithuanian "high-risk system" criteria (see §9 and `[LT-PQC-GUIDELINES, §3.2.4]`).
3. **Supplier integration** via PQC contract clauses, "PQC-ready" procurement, and machine-readable attestations linked from SBOMs to CBOMs (§13).

## 2.5 Outcome

By following PAREK, an organisation builds **crypto-agility**: inventories, risk scores and migration evidence that support compliance and supervisory dialogue. PAREK **recommends** controls and artefacts that **help map** to obligations under NIS2, DORA, the Cyber Resilience Act, eIDAS 2, GDPR and the Lithuanian Cyber Security Law `[EU-NIS2, EU-DORA, EU-CRA, EU-EIDAS-2, EU-GDPR, LT-CSL]` — but **only statutes, regulations and national implementing acts create binding legal duties**; meeting every recommendation is neither automatic compliance nor a substitute for entity-specific legal advice. Stakeholder trust is preserved through the transition window, including the long tail when classical and post-quantum primitives must coexist via hybrid deployments.

For an objective comparison of PAREK against ETSI TR 104 016, the TNO PQC Migration Handbook, and NIST NCCoE SP 1800-38, see [docs/positioning.md](../docs/positioning.md). A Lithuanian practitioner summary is available in [docs/lt/README.md](../docs/lt/README.md).

A consolidated reference list lives in §20.