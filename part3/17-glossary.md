---
title: "17 Glossary & Acronyms (CEN/CENELEC & ISO-aligned)"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
---

# 17  Glossary & Acronyms (CEN/CENELEC & ISO‑aligned)


> **Purpose** – harmonise terminology across the handbook and supplier communications.  Definitions derive, where possible, from authoritative European standards: **CEN/CENELEC Guide 30:2015** (*European Standardisation – Vocabulary*), **EN ISO/IEC 2382** (*Information technology – Vocabulary*) and **ETSI TR 103 684** (*Algorithm Agility and Post‑Quantum Cryptography*).  Where no official wording exists, the editorial team supplies a consensual definition.

_Abbreviations are ordered alphabetically; initialisms are uppercase, terms are in Title Case._

| Term / Acronym | Definition (EU standard reference) |
| -------------- | ----------------------------------- |
| **AES** – Advanced Encryption Standard | Symmetric block cipher standardised in ISO/IEC 18033‑3. |
| **Algorithm Agility** | Ability of a system to support, select and switch between multiple cryptographic algorithms with minimal impact (ETSI TR 103 684). |
| **CBOM** – Cryptography Bill of Materials | Machine‑readable inventory of algorithms, keys, certificates and crypto modules contained in a product; extension to CycloneDX v1.6 (CEN/CENELEC draft prEN 17720). |
| **CEN** – Comité Européen de Normalisation | European Committee for Standardization responsible for non‑electrotechnical standards. |
| **CENELEC** – Comité Européen de Normalisation Électrotechnique | European Committee for Electrotechnical Standardization. |
| **CRQC** – Cryptographically Relevant Quantum Computer | Quantum computer capable of performing Shor‑style attacks on RSA/ECC keys of practical length (EN ISO/IEC 2382‑37 draft). |
| **CRA** – Cyber Resilience Act | Regulation (EU) 2024/2847 — horizontal cybersecurity for products with digital elements; machine-readable SBOM required; vulnerability reporting from 2026-09-11; main obligations from 2027-12-11. |
| **CSA / NCSA** – Lithuanian Cyber Security Authority | NKSC (Nacionalinis kibernetinio saugumo centras prie KAM). |
| **CVSS** – Common Vulnerability Scoring System | Industry standard for rating IT vulnerabilities (ISO/IEC 30111). |
| **Dilithium** | Former project name for **ML-DSA** (FIPS 204); use ML-DSA in new designs. |
| **DORA** – Digital Operational Resilience Act | EU regulation 2022/2554 on ICT risk management for the financial sector. |
| **DSSE** – Dead Simple Signing Envelope | JSON envelope format binding artefact digests and signature metadata (in-toto / Sigstore). |
| **ENISA** – European Union Agency for Cybersecurity | EU agency providing guidance on cybersecurity and cryptography. |
| **eIDAS 2** | Regulation (EU) 2024/1183 amending (EU) No 910/2014 — European Digital Identity Framework. |
| **ETSI** – European Telecommunications Standards Institute | Standards body producing ICT technical specs (e.g., ETSI TS 119 996 on algorithm agility). |
| **FAL** – Forbidden Algorithm List | Organisational list banning weak or deprecated algorithms (internal policy; reference CRA Art 23). |
| **FIPS** – Federal Information Processing Standard | U.S. Government cryptography standards (e.g., FIPS 203 ML‑KEM). |
| **FN-DSA** | Fast-Fourier-Transform NTRU-Lattice-based Digital Signature Algorithm; **FIPS 206 in development** (NIST PQC programme; formerly FALCON). |
| **HNDL** – Harvest‑Now‑Decrypt‑Later | Attack model where adversary stores encrypted data today to decrypt after CRQC becomes available (CEN/CENELEC use case). |
| **HSM** – Hardware Security Module | Physical device safeguarding cryptographic keys and operations (ISO/IEC 19790). |
| **HQC** – Hamming Quasi-Cyclic | Code-based KEM selected by NIST in March 2025 as a backup to ML-KEM `[NIST-IR-8545]`. |
| **Hybrid Key Exchange** | Protocol combining classical and post‑quantum Key Encapsulation Mechanisms (KEMs) to derive a shared secret (IETF RFC 10024 for TLS 1.3 named groups e.g. X25519MLKEM768). |
| **ISO** – International Organization for Standardization | Global standardisation body collaborating with IEC on IT. |
| **Key Governance** | Processes and controls ensuring lifecycle management of cryptographic keys (EN ISO/IEC 27002:2022, 10.10). |
| **KAM** – Krašto apsaugos ministerija | Lithuanian Ministry of National Defence; PQC transition coordinator (`pqc@kam.lt`). |
| **Kyber** | Former project name for **ML-KEM** (FIPS 203); use ML-KEM in new designs. |
| **ML-DSA** | Module-Lattice-based Digital Signature Algorithm — NIST FIPS 204 (formerly CRYSTALS-Dilithium). |
| **ML-KEM** | Module-Lattice-based Key-Encapsulation Mechanism — NIST FIPS 203 (formerly CRYSTALS-Kyber). |
| **MTTR‑C** – Mean Time to Remediate Crypto | Average time to replace or fix weak cryptography after detection (DORA ICT RTS draft). |
| **NIS 2** | Directive (EU) 2022/2555 on measures for a high common level of cybersecurity across the Union. |
| **NIS-CG** – NIS Cooperation Group | EU group of Member States that published the PQC Coordinated Implementation Roadmap on 11 June 2025 `[NIS-CG-PQC-ROADMAP]`. |
| **NKSC** – Nacionalinis kibernetinio saugumo centras | Lithuanian National Cyber Security Centre (under KAM); supervisory authority for essential/important entities. |
| **OCSP** – Online Certificate Status Protocol | Internet X.509 revocation protocol (IETF RFC 6960). |
| **PAREK** | Five‑stage EU PQC transition framework: **P**‑Inventory, **A**‑Risk Assessment, **R**‑Road‑mapping, **E**‑Execution, **K**‑Governance. |
| **PQC** – Post‑Quantum Cryptography | Cryptographic primitives believed secure against quantum adversaries (ISO/IEC 2382‑37 draft term). |
| **PQC-ready procurement** | Lithuanian principle from `[LT-PQC-GUIDELINES, §3.2.6]` requiring configuration-level crypto-agility, hybrid support and a supplier PQC roadmap. |
| **ProtectEU** | EU Internal Security Strategy presented 1 April 2025 — names PQC deployment as a foundational measure. |
| **QACKER** – Quantum Hacker | Community-driven portal tracking quantum exploits and proof‑of‑concept attacks on classical cryptography (<https://www.qacker.com>). |
| **QARS** – Quantum‑Adjusted Risk Score | Composite metric weighting shelf‑life, migration effort and threat horizon. |
| **QTSP** – Qualified Trust Service Provider | Entity providing qualified trust services under eIDAS 2. |
| **RSA** | Public‑key cryptosystem based on integer factorisation (ISO/IEC 14888‑2). |
| **SBOM** – Software Bill of Materials | List of software components in a product (ISO/IEC 5962:2021 – SPDX). |
| **SCB** – Supplier Cryptography Board | Governance forum reviewing supplier PQC readiness (§13). |
| **Shor’s Algorithm** | Quantum algorithm for factoring and discrete logarithms (ISO/IEC 2382‑37 ref). |
| **SLH-DSA** | Stateless Hash-Based Digital Signature Algorithm — NIST FIPS 205 (formerly SPHINCS+). |
| **SPHINCS+** | Former project name for **SLH-DSA** (FIPS 205); use SLH-DSA in new designs. |
| **TLS 1.3** | Transport Layer Security protocol version 1.3 (IETF RFC 8446). |
| **X.509 Certificate** | Public‑key certificate standard (ITU‑T X.509; also ISO/IEC 9594‑8). |


## Notes on usage
- Where CEN/CENELEC or ISO vocabulary provides an exact wording, that phrasing is preferred verbatim.
- Internal policy acronyms (e.g., QARS, SCB) are capitalised to signal organisational scope.
- Terms introduced by NIST but not yet in ISO (e.g., ML‑KEM) keep NIST naming with cross‑reference to pending ISO work items.
