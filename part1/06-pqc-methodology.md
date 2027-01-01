---
title: "6 PQC Methodology"
authors: PAREK Editorial Team
revision: 0.4.2
date: 2027-01-01
---

# 6 PQC Methodology

## 6.1 Purpose and position of this chapter

This methodology bridges the *why* articulated in the quantum-threat literature with the practical *how* codified in the PAREK framework. It supplies a repeatable lifecycle — *discover → assess → plan → execute → improve* — that any EU organisation can embed in its security management system and map onto the milestones of the EU Coordinated Implementation Roadmap (first steps 2026, high-risk cut-over 2030, medium-risk completion 2035) `[NIS-CG-PQC-ROADMAP, EC-REC-2024-1101]` and the Lithuanian PQC milestones (2027-05-01 / 2031-01-01 / 2036-01-01) under **Government Resolution No. 185** `[LT-GOV-RES-185]` (operationalised via `[LT-PQC-GUIDELINES]`).

## 6.2 Scientific foundation

**Quantum risk geometry.** Shor's and Grover's algorithms prove that once a *cryptographically-relevant quantum computer* (CRQC) exists, RSA/ECC and many symmetric-key constructions lose their assumed security margins. The most widely used quantitative model is the *Mosca Inequality*:

> **T<sub>shelf-life</sub> + T<sub>migration</sub> > T<sub>threat</sub> ⇒ data will be exposed.**

Shelf-life of the data, the organisation's migration time, and the expert-assessed CRQC timeline must be evaluated together; breaches can begin long before a CRQC is built through *Harvest-Now-Decrypt-Later* (HNDL) attacks `[KAGAI-2025, BLANCO-ROMERO-2026]`.

**Expert forecasts.** The 2024 Global Risk Institute survey gives a median estimate of 11–15 years for a CRQC able to break RSA-2048, but with a heavy tail of earlier arrivals; the 2025 Executive Perspective shows financial-sector CISOs shortening their internal "must-migrate-by" date by ~2 years `[GRI-2024, GRI-2025]`. Gidney & Ekerå's resource estimate (~20 M noisy qubits, ~8 hours) and subsequent error-correction progress validate that such a machine is an engineering — rather than scientific — challenge `[GIDNEY-EKERA-2023, IBM-ROADMAP-2025]`. Because these forecasts shift annually, the methodology demands continuous refresh of *T<sub>threat</sub>*.

**Standards landscape.** In August 2024 NIST issued the first three PQC FIPS standards `[NIST-FIPS-203, NIST-FIPS-204, NIST-FIPS-205]`:

* **FIPS 203 — ML-KEM** (lattice KEM, formerly CRYSTALS-Kyber)
* **FIPS 204 — ML-DSA** (lattice signatures, formerly CRYSTALS-Dilithium)
* **FIPS 205 — SLH-DSA** (stateless hash-based signatures, formerly SPHINCS+)

NIST has since:

* selected **HQC** (a code-based KEM) as a backup to ML-KEM, March 2025 `[NIST-IR-8545]`;
* continued **FIPS 206 (FN-DSA / Falcon)** *in development* per the NIST PQC standardisation programme `[NIST-FIPS-206-DRAFT]`;
* published **NIST SP 800-227** (**final**, September 2025) with KEM-usage recommendations `[NIST-SP-800-227]`;
* announced on **2026-12-30** an **accelerated cryptographic algorithm transition schedule** `[NIST-ALG-TRANSITION-2026]`: ECC < 384 bits (P-256, Ed25519) deprecated now, disallowed for new use after **2027-12-31** (limited legacy verify/recompute exceptions); RSA and ≥384-bit curves deprecated after **2028-12-31**; broader disallowance planned after **2032-12-31**; classical algorithms remain permitted as one input to approved composite/hybrid key establishment. This schedule **supersedes NIST IR 8547 for transition dates** `[NIST-IR-8547]`.

The decision rule is: design choices default to ML-KEM, ML-DSA and SLH-DSA, with FN-DSA reserved for compact-signature niches once FIPS 206 is final, and HQC kept as a contingency if a serious lattice break emerges. ETSI parallel work (`[ETSI-TR-103-619, ETSI-TR-104-016]`) and the Lithuanian KAM guidelines `[LT-PQC-GUIDELINES]` align with this hierarchy.

## 6.3 Design principles

1. **Crypto-agility first.** Architectures must allow hot-swapping of primitives, parameters and OIDs without forklift upgrades `[NIST-CSWP-39, OLZAK-2026, KUNTEGOWDA-2026]`.
2. **Inventory before surgery.** Every migration failure studied by TNO traced back to an incomplete asset list; inventory is therefore a non-negotiable gate `[TNO-PQC-HANDBOOK-2]`.
3. **Hybrid ≥ single-stack** during the transition. Run lattice or code-based primitives *alongside* ECC/RSA until classical can be retired. NIST's composite/hybrid guidance and **RFC 10024** TLS groups (X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024) confirm that hybrid key exchange halves rollback risk `[NIST-ALG-TRANSITION-2026, IETF-RFC-10024]`.
4. **Evidence over assertion.** Each stage outputs machine-readable artefacts — CBOMs (CycloneDX **1.6 or 1.7**, component type **`cryptographic-asset`** with `cryptoProperties`), risk scores and migration run-books — that auditors and regulators can parse automatically `[CycloneDX-1.6, CycloneDX-1.7, NIST-SP-1800-38C]`.
5. **PQC-ready procurement.** Per `[LT-PQC-GUIDELINES, §3.2.6]`, every newly acquired IT, network or security solution must (a) allow deployment of standardised PQC algorithms, (b) ensure crypto agility at the configuration level, and (c) support hybrid solutions during the transition.

## 6.4 Lifecycle phases

### 6.4.1 Phase 0 — Programme mobilisation

A short mobilisation sprint (4–6 weeks) assigns roles, secures budget and ratifies the scope statements defined in §3. KAM recommends naming a project lead and a multi-disciplinary team covering IT, cybersecurity, risk, legal/compliance, infrastructure operations and supplier management `[LT-PQC-GUIDELINES, §3.2.1]`.

### 6.4.2 Phase 1 — Cryptographic discovery & inventory ("P" in PAREK)

**Objective.** Build a *single source of truth* describing every algorithm, key, certificate, protocol, hardware module and crypto-library instance.

**Process.**

* Crawl binaries and source trees with pattern-matching and dynamic-analysis tools `[NIST-SP-1800-38C]`.
* Enrich findings with network captures and certificate-transparency logs.
* Normalise results into a **Cryptography Bill of Materials (CBOM)** — CycloneDX 1.6 or 1.7 with component type **`cryptographic-asset`** and `cryptoProperties` — supporting >20 asset types (algorithm, protocol, key, seed, nonce, etc.) `[CycloneDX-1.6, CycloneDX-1.7]`.
* Link CBOMs back to software SBOMs via *bom-link* URNs so each application instance can be traced to its crypto footprint.
* Tag each asset against the Lithuanian inventory schema `[LT-CRYPTO-INVENTORY-FORM]` for entities subject to the KAM/NKSC regime.

**Output artefacts.**

* CBOM JSON (one per application or shared library)
* Discovery tooling report with false-positive triage
* Gap register listing unscanned networks or black-box third-party services
* Mapping to the Lithuanian inventory taxonomy where applicable

### 6.4.3 Phase 2 — Quantum risk assessment ("A")

**Objective.** Quantify urgency and migration difficulty, then classify systems into EU "high / medium / low" buckets and the Lithuanian "high quantum-risk" category (criteria 55.4.1–55.4.5).

**Scoring model.** Extend Mosca's inequality into a composite *Quantum-Adjusted Risk Score (QARS)* aligned with pqc.lt and `scripts/qars_calc.py`:

```
QARS_linear = w1·min(T_shelf-life/T_threat, 2.0) + w2·min(T_migration/T_buffer, 2.0)
            + w3·Data_Sensitivity + w4·Exposure_Surface + w5·Compliance_Penalty

QARS = clamp(QARS_linear, 0, 1)
```

Defaults: `T_threat = 12` years, `T_buffer = 3` years; weights **0.30 / 0.20 / 0.25 / 0.15 / 0.10**; require finite inputs, `T_threat > 0`, `T_buffer > 0`, nonnegative durations, normalized factors and nonnegative weights summing to one. Risk bands (contiguous): **Low** if QARS < 0.35; **Medium** if 0.35 ≤ QARS < 0.65; **High** if QARS ≥ 0.65. **After** the base score is computed, where the applicable system meets any Lithuanian high-risk criterion (55.4.1–55.4.5), PAREK applies a methodological **floor of 0.65** (not an additive or statutory numeric term). The legal classification concerns the system; an asset may inherit it. Retain the base score and record the assessed yes/no/unknown classification separately. Unknown is not assessed-negative and does not receive a final policy score. Full parameter tables and worked examples are in §9; reference implementation: `scripts/qars_calc.py`.

**Output artefacts.**

* Per-system risk dossier (QARS, assumptions, reviewer sign-off)
* Heat-map dashboard for C-suite and board reporting
* High-risk-system register feeding the supervisor (NKSC for Lithuanian essential entities)

### 6.4.4 Phase 3 — Road-mapping & readiness planning ("R")

**Objective.** Translate scores into dated, budgeted work-packages aligned with EU and Lithuanian milestones.

**Steps.**

1. **Prioritise** systems with QARS ≥ 0.65 *or* meeting any LT high-risk criterion for immediate pilot migration.
2. **Allocate buffer time** for external dependencies (HSM firmware awaiting FIPS 203 validation, browser PQC stable channel, etc.).
3. **Sequence pilots** to maximise knowledge reuse — start with a low-volume API gateway, then propagate the playbook.
4. **Integrate supplier clauses** requiring CBOM delivery and PQC-ready firmware by **2028** for high-risk contracts (§13).

### 6.4.5 Phase 4 — Execution & migration ("E")

**Objective.** Replace — or wrap in hybrid mode — all quantum-vulnerable primitives, while preserving service levels.

**Preferred migration patterns (rationale in brackets):**

* **ML-KEM-in-TLS 1.3 hybrid (X25519MLKEM768 per RFC 10024)** — ships as default keyshare in OpenSSL 3.5 LTS; field measurements confirm sub-millisecond cryptographic overhead `[OPENSSL-3.5, OLUSHOLA-2026, SETYOWATI-2025, IETF-RFC-10024]`.
* **ML-DSA signatures for code signing and X.509** — larger certificates (~3–4 kB) but acceptable for CI/CD.
* **SLH-DSA for long-life artefacts (firmware, legal archives)** — stateless hash-based design with minimal cryptanalysis uncertainty.
* **FN-DSA for root/intermediate CAs** (once FIPS 206 is final) — compact signatures suit infrequent, high-stakes signing.
* **Double-wrap archives** — encrypt payload with AES-256-GCM (or AEAD); use ML-KEM (or hybrid KEM) only for **key transport**: run a KDF (e.g. HKDF) on the shared secret, then **AES-KW** or AEAD key wrapping for the content key — **not** direct ML-KEM encryption of application data. HQC remains a longer-term KEM contingency.
* **Hybrid transition** — prefer **composite / hybrid** mechanisms per ECCG *Agreed Cryptographic Mechanisms v3.0* and IETF profiles (`X25519MLKEM768`, nested signatures). **Classical algorithms remain permitted inside approved hybrid schemes** during transition; standalone classical-only public-key use is what deprecation policy targets.

**Change-control safeguards.** Each rollout includes a cryptographic *canary test*, real-time telemetry on handshake success rates, and a rollback plan tied to traffic shadowing.

### 6.4.6 Phase 5 — Key-governance & continuous improvement ("K")

**Objective.** Ensure that once migrated, systems stay quantum-resilient.

**Controls.**

* **Continuous CBOM scanning** — tiered delta scans per §8.7 (hourly / nightly / weekly by criticality); policy engines flag any newly imported RSA/ECC library versions outside approved hybrids.
* **Policy attestation via CycloneDX Attestations** — suppliers attach machine-readable claims linking binaries to NIST/FIPS conformity.
* **Crypto-agility playbooks** — algorithm-independent keystores, versioned protocol negotiation, feature flags `[NIST-CSWP-39]`.
* **Metric suite** — Mean Time To Remediate Weak Crypto (MTTR-C), % assets with valid CBOM, % PQC certificates in production. Feeds NIS2 supervisory reporting and Lithuanian NKSC oversight.

## 6.5 Embedding the methodology in EU governance

Member States publish national PQC roadmaps and pilot results into the EU PQC expert sub-group (NIS Cooperation Group) `[NIS-CG-PQC-ROADMAP]`. By harmonising metrics and artefacts (CBOM JSON, QARS spreadsheets, FIPS certificate IDs) the methodology enables cross-border comparability and pooled threat-intelligence. For Lithuanian entities the same artefacts feed the NKSC oversight pipeline.

## 6.6 Limitations and future research

While lattice-based KEMs lead standardisation, code-based (HQC, Classic McEliece) and hash-based families remain critical fall-backs. Recent peer-reviewed work demonstrates real higher-order side-channel attacks on protected ML-KEM/ML-DSA implementations `[TOSUN-2025]`, validating that *implementation security* — not just algorithm security — is the operational risk surface. Hardware-acceleration research is converging on unified ML-KEM/ML-DSA cores `[NI-2025, DOBIAS-2025, SHRIVASTAVA-2025]`, which simplify HSM and embedded deployments. The methodology therefore reserves an **Experimental Track** for low-volume prototypes (HQC, FN-DSA, hybrid certificates) and budgets for **annual model recalibration**.

## 6.7 Conclusion

This PQC Methodology equips EU and Lithuanian organisations with a science-grounded, regulator-aligned and audit-ready pathway from cryptographic discovery to long-term quantum resilience. By anchoring every decision in measurable artefacts — CBOMs, risk scores, migration run-books — and iterating through the PAREK lifecycle, enterprises can defend today's and tomorrow's data against the quantum horizon.
