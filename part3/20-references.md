---
title: "20 Consolidated References"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
---

# 20 Consolidated References

> **Purpose** — provide a single, citable bibliography for the PAREK Framework. Every chapter cross-references entries here using the bracketed identifier format `[ID]`. Entries are grouped by source type and sorted within each group. URLs and DOIs were verified on **2027-01-01**.

---

## 20.1 International standards (NIST, ISO/IEC, IEEE, IETF)

| ID | Reference |
|----|-----------|
| **[NIST-FIPS-203]** | National Institute of Standards and Technology. (2024). *FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)*. NIST. <https://csrc.nist.gov/pubs/fips/203/final> |
| **[NIST-FIPS-204]** | National Institute of Standards and Technology. (2024). *FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA)*. NIST. <https://csrc.nist.gov/pubs/fips/204/final> |
| **[NIST-FIPS-205]** | National Institute of Standards and Technology. (2024). *FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA)*. NIST. <https://csrc.nist.gov/pubs/fips/205/final> |
| **[NIST-FIPS-206-DRAFT]** | National Institute of Standards and Technology. *FIPS 206 — FN-DSA (FALCON)* — **in development** under the NIST PQC standardization programme (not yet final). <https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization> |
| **[NIST-ALG-TRANSITION-2026]** | National Institute of Standards and Technology. (2026-12-30). *Accelerating the transition to post-quantum cryptography algorithms*. NIST CSRC announcement. <https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition> — organisational transition timelines should follow this notice and SP 800-131A updates; supersedes draft transition dates in IR 8547 for planning purposes. |
| **[NIST-IR-8547]** | National Institute of Standards and Technology. (2024–2025). *NIST IR 8547 — Transition to Post-Quantum Cryptography Standards*. <https://csrc.nist.gov/pubs/ir/8547/ipd> — **Note:** specific transition *dates* in the IPD are superseded by `[NIST-ALG-TRANSITION-2026]` for enterprise roadmaps; retain for background analysis only. |
| **[NIST-IR-8545]** | National Institute of Standards and Technology. (2025). *NIST IR 8545 — Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process* (HQC selection). <https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf> |
| **[NIST-CSWP-39]** | Chen, L. (2025). *NIST CSWP 39 — Considerations for Achieving Cryptographic Agility: Strategies and Practices* (2nd public draft, July 2025). <https://doi.org/10.6028/nist.cswp.39.2pd> |
| **[NIST-SP-800-227]** | National Institute of Standards and Technology. (2025). *NIST SP 800-227 — Recommendations for Key-Encapsulation Mechanisms* (**final**, September 2025). <https://csrc.nist.gov/pubs/sp/800/227/final> |
| **[NIST-SP-1800-38B]** | NIST National Cybersecurity Center of Excellence. (2025). *NIST SP 1800-38B — Migration to Post-Quantum Cryptography: Quantum-Resistant Cryptography Technology Interoperability and Performance Report*. <https://csrc.nist.gov/pubs/sp/1800/38/b/final> |
| **[NIST-SP-1800-38C]** | NIST National Cybersecurity Center of Excellence. (2025). *NIST SP 1800-38C — Migration to Post-Quantum Cryptography: Cryptographic Discovery*. <https://csrc.nist.gov/pubs/sp/1800/38/c/final> |
| **[NIST-SP-800-208]** | Cooper, D., et al. (2020). *NIST SP 800-208 — Recommendation for Stateful Hash-Based Signature Schemes*. <https://csrc.nist.gov/pubs/sp/800/208/final> |
| **[NIST-SP-800-57]** | Barker, E. (2020). *NIST SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*. <https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final> |
| **[NSA-CNSA-2.0]** | National Security Agency. (2024–2025). *Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) Algorithms*. <https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF> |
| **[ISO-27002]** | International Organization for Standardization. (2022). *ISO/IEC 27002:2022 — Information security controls* (cl. 8.24 Use of cryptography). |
| **[ISO-19790]** | International Organization for Standardization. (2025). *ISO/IEC 19790:2025 — Security requirements for cryptographic modules*. |
| **[IEEE-1363]** | IEEE Standards Association. (1363) family — Standard Specifications for Public-Key Cryptography (legacy reference for migration mapping). |
| **[IETF-RFC-8446]** | Rescorla, E. (2018). *RFC 8446 — The Transport Layer Security (TLS) Protocol Version 1.3*. IETF. <https://datatracker.ietf.org/doc/html/rfc8446> |
| **[IETF-RFC-10024]** | Kwiatkowski, K., et al. (2026). *RFC 10024 — Post-Quantum Hybrid Key Exchange for TLS 1.3*. Named groups include `X25519MLKEM768`, `SecP256r1MLKEM768`, and `SecP384r1MLKEM1024`. IETF. <https://datatracker.ietf.org/doc/html/rfc10024> |
| **[IETF-DRAFT-HYBRID-TLS]** | Stebila, D., Fluhrer, S., & Gueron, S. (2025–2026). *Hybrid key exchange in TLS 1.3* (`draft-ietf-tls-hybrid-design`). IETF. <https://datatracker.ietf.org/doc/draft-ietf-tls-hybrid-design/> — historical; hybrid design guidance largely realised in `[IETF-RFC-10024]`. |
| **[IETF-DRAFT-MLKEM-TLS]** | Kwiatkowski, K., et al. (2024–2026). *ML-KEM Post-Quantum Key Agreement for TLS 1.3* (`draft-kwiatkowski-tls-ecdhe-mlkem`). IETF. <https://datatracker.ietf.org/doc/draft-kwiatkowski-tls-ecdhe-mlkem/> — superseded by `[IETF-RFC-10024]`. |
| **[IETF-LAMPS-FN-DSA]** | Turner, S. (2025). *Use of the FN-DSA Signature Algorithm in the Cryptographic Message Syntax (CMS)* (`draft-turner-lamps-cms-fn-dsa`). IETF. <https://datatracker.ietf.org/doc/draft-turner-lamps-cms-fn-dsa/> |
| **[CycloneDX-1.6]** | OWASP CycloneDX. (2024). *CycloneDX 1.6 Specification — `cryptographic-asset` components and cryptoProperties*. <https://cyclonedx.org/docs/1.6/json/> |
| **[CycloneDX-1.7]** | OWASP CycloneDX. (2026). *CycloneDX 1.7 Specification*. <https://cyclonedx.org/docs/1.7/json/> |
| **[ECCG-ACM-3.0]** | European Cybersecurity Certification Group (ECCG) / SOG-IS community. (2026-12). *Agreed Cryptographic Mechanisms (ACM) v3.0*. EU cybersecurity certification context; agreed mechanism catalogue for CC evaluation communities. (No single public permalink — cite title and date in audit evidence.) |

## 20.2 European Union law and policy

| ID | Reference |
|----|-----------|
| **[EU-NIS2]** | European Parliament & Council. (2022). *Directive (EU) 2022/2555 on measures for a high common level of cybersecurity across the Union (NIS2 Directive)*. OJ L 333, 14.12.2022. <https://eur-lex.europa.eu/eli/dir/2022/2555/oj> |
| **[EU-DORA]** | European Parliament & Council. (2022). *Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA)*. OJ L 333, 14.12.2022. <https://eur-lex.europa.eu/eli/reg/2022/2554/oj> |
| **[EU-CRA]** | European Parliament & Council. (2024). *Regulation (EU) 2024/2847 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act)*. OJ L, 23.10.2024. <https://eur-lex.europa.eu/eli/reg/2024/2847/oj> — vulnerability/incident reporting **active 2026-09-11**; **main obligations 2027-12-11**; **machine-readable SBOM required** for manufacturers; **CBOM not mandated** (PAREK optional extension). |
| **[EU-EIDAS-2]** | European Parliament & Council. (2024). *Regulation (EU) 2024/1183 amending Regulation (EU) No 910/2014 as regards establishing the European Digital Identity Framework (eIDAS 2)*. OJ L, 11.04.2024. <https://eur-lex.europa.eu/eli/reg/2024/1183/oj> |
| **[EU-GDPR]** | European Parliament & Council. (2016). *Regulation (EU) 2016/679 — General Data Protection Regulation*. <https://eur-lex.europa.eu/eli/reg/2016/679/oj> |
| **[EC-REC-2024-1101]** | European Commission. (2024). *Commission Recommendation (EU) 2024/1101 of 11 April 2024 on a Coordinated Implementation Roadmap for the transition to Post-Quantum Cryptography*. <https://eur-lex.europa.eu/eli/reco/2024/1101/oj> |
| **[NIS-CG-PQC-ROADMAP]** | NIS Cooperation Group. (2025). *A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography* (published 11 June 2025). European Commission. <https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography> |
| **[EU-PROTECTEU]** | European Commission. (2025). *ProtectEU — A new European Internal Security Strategy*. Communication COM(2025), 1 April 2025. <https://commission.europa.eu/topics/internal-security/protecteu_en> |
| **[ENISA-PQC-2025]** | European Union Agency for Cybersecurity (ENISA). (2025 update). *Post-Quantum Cryptography: Current State and Quantum Mitigation*. <https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation> |
| **[EU-JOINT-PQC-2024]** | 18 EU cybersecurity authorities incl. NKSC (Lithuania) & KAM. (2024-11-27). *Joint statement: Securing tomorrow, today — Transitioning to Post-Quantum Cryptography*. <https://cyber.gouv.fr/sites/default/files/document/joint-statement-on-the-transition-to-post-quantum-cryptography-2024-11-27.pdf> |

## 20.3 Lithuanian law and national guidance

| ID | Reference |
|----|-----------|
| **[LT-CSL]** | Lietuvos Respublikos Seimas. (2014, amended 2024). *Lietuvos Respublikos kibernetinio saugumo įstatymas* (Law No XII-1428 — Republic of Lithuania Law on Cyber Security). Consolidated text in force since 18 October 2024 transposing NIS2. <https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.488824/asr> |
| **[LT-CSL-IMPLEMENTING-RES]** | Vyriausybė LR. (2024-11-12). *Resolution on the implementation of the Republic of Lithuania Law on Cyber Security* (recast aligned with NIS2). |
| **[LT-GOV-RES-185]** | Lietuvos Respublikos Vyriausybė. (2026-03-25). *Vyriausybės nutarimas Nr. 185* — binding national post-quantum cryptography transition deadlines (aligned with `[LT-PQC-GUIDELINES]` milestones). |
| **[LT-NKSC-PQC-2026-12]** | Nacionalinis kibernetinio saugumo centras. (2026-12-05). *Reminder to essential entities on PQC transition deadlines* (Government Resolution No. 185 obligations). |
| **[LT-PQC-DECISION]** | Vyriausybė LR. (2026). *Government decision approving the national post-quantum cryptography transition direction* (announcement, NKSC, March 2026). <https://nksc.lrv.lt/lt/naujienos/ilgalaikiam-saugumui-postkvantine-kriptografija-vyriausybe-patvirtino-krypti-O8A/> |
| **[LT-PQC-GUIDELINES]** | Krašto apsaugos ministerija. (2026-02-17). *Perėjimo prie postkvantinės kriptografijos gairės* (Post-Quantum Cryptography Transition Guidelines), 38 pp. <https://kam.lt/wp-content/uploads/2026/03/Perejimo-prie-PQC-gaires-006.pdf> |
| **[LT-CRYPTO-INVENTORY-GAIRES]** | Krašto apsaugos ministerija. (2026-02-17). *Kriptografijos taikymo inventorizacijos gairės* (Cryptography Inventory Guidelines), 20 pp. <https://kam.lt/wp-content/uploads/2026/03/Kriptografijos-taikymo-inventorizacijos-gaires.pdf> |
| **[LT-CRYPTO-INVENTORY-FORM]** | Krašto apsaugos ministerija. (2026). *Kriptografijos inventorizacijos forma* (Cryptography inventory form, .xlsx template). <https://kam.lt/wp-content/uploads/2026/03/Priedas.-Kriptografijos-inventorizacijos-formafinal-.xlsx> |
| **[LT-KAM-PQC-PORTAL]** | Krašto apsaugos ministerija. *Postkvantinė kriptografija — portal & contact (pqc@kam.lt)*. <https://kam.lt/postkvantine-kriptografija/> |
| **[LT-NKSC]** | Nacionalinis kibernetinio saugumo centras prie KAM. *Pradžia*. <https://nksc.lrv.lt/lt/> |

## 20.4 ETSI / CEN-CENELEC

| ID | Reference |
|----|-----------|
| **[ETSI-TR-103-619]** | ETSI. (2024–2025). *TR 103 619 — Migration strategies and recommendations to Quantum-Safe schemes*. <https://www.etsi.org/deliver/etsi_tr/103600_103699/103619/> |
| **[ETSI-TR-104-016]** | ETSI. (2025). *TR 104 016 V1.1.1 — CYBER; Quantum-Safe Cryptography (QSC); A Repeatable Framework for Quantum-Safe Migrations*. <https://www.etsi.org/deliver/etsi_tr/104000_104099/104016/> |
| **[ETSI-TS-119-996]** | ETSI. (2024). *TS 119 996 — Algorithm Agility Guidance for digital signatures and trust services*. |
| **[ETSI-TR-103-684]** | ETSI. *TR 103 684 — Algorithm Agility and Post-Quantum Cryptography*. |

## 20.5 Industry / community guidance

| ID | Reference |
|----|-----------|
| **[TNO-PQC-HANDBOOK-2]** | TNO. (2024). *The PQC Migration Handbook (2nd edition)*. <https://publications.tno.nl/publication/34643386/HuoiOh/TNO-2024-pqc-en.pdf> |
| **[GRI-2024]** | Global Risk Institute. (2024). *Quantum Threat Timeline Report 2024*. <https://globalriskinstitute.org/publication/2024-quantum-threat-timeline-report/> |
| **[GRI-2025]** | Global Risk Institute. (2025). *Quantum Threat Timeline 2025: Executive Perspectives on Barriers to Action*. <https://globalriskinstitute.org/publication/quantum-threat-timeline-2025-executive-perspectives-on-barriers-to-action/> |
| **[IBM-ROADMAP-2025]** | IBM. (2025). *IBM Quantum Roadmap (2025 update — Nighthawk, Loon, Kookaburra, Cockatoo, Starling)*. <https://www.ibm.com/roadmaps/quantum/2025/> |
| **[IBM-LOON-2025]** | IBM. (2025-11-12). *IBM delivers new quantum processors, software, and algorithm breakthroughs on path to advantage and fault tolerance*. <https://newsroom.ibm.com/2025-11-12-ibm-delivers-new-quantum-processors,-software,-and-algorithm-breakthroughs-on-path-to-advantage-and-fault-tolerance> |
| **[OPENSSL-3.5]** | OpenSSL Project. (2025-04-08). *OpenSSL 3.5.0 LTS Final Release — native ML-KEM, ML-DSA, SLH-DSA*. <https://openssl-library.org/post/2025-04-08-openssl-35-final-release/> |
| **[CEPS-2025]** | CEPS Task Force. (2025). *Strengthening the EU transition to a quantum-safe world*. <https://cdn.ceps.eu/2025/12/2025-12-Quantum-TF-report-formatted.pdf> |
| **[EUROPOL-QSFF-2025]** | Europol Quantum Safe Financial Forum. (2025-02-07). *Recommendations to European banks*. (Reuters coverage) <https://www.reuters.com/technology/cybersecurity/europol-body-banks-should-prepare-quantum-computer-risk-now-2025-02-07/> |
| **[TOSHIBA-PQC-BRIDGE-2026]** | Toshiba Europe. (2026-03-02). *Toshiba enables global connectivity for quantum-safe networks with PQC bridging solution* (integrates PQC with the Toshiba Key Distribution System to interlink geographically separated QKD networks). <https://www.toshiba.eu/quantum/news/toshiba-enables-global-connectivity-for-quantum-safe-networks-with-bridging-solution/> |

## 20.6 Peer-reviewed publications, 2025–2026

| ID | Reference |
|----|-----------|
| **[KHAN-2025]** | Khan, Q. M., Purification, S., & Chang, S.-Y. (2025). Post-Quantum Key Exchange and Subscriber Identity Encryption in 5G Using ML-KEM (Kyber). *Information*, 16(7), 617. <https://doi.org/10.3390/info16070617> |
| **[NI-2025]** | Ni, Z., Khalid, A., & Liu, W. (2025). A Highly Hardware Efficient ML-KEM Accelerator with Optimised Architectural Layers. *ACM Transactions on Embedded Computing Systems*, 24(2), 1–24. <https://doi.org/10.1145/3708469> |
| **[TOUFIK-2026]** | Toufik, D. M., & Khaiat, S. B. (2026). Performance Analysis of NIST Standardized Post-Quantum Cryptography Algorithms in Resource-Constrained IoT Environments. *Springer Nature LLC* (preprint). <https://doi.org/10.21203/rs.3.rs-8980683/v1> |
| **[ABDULRAHMAN-2025]** | Abdulrahman, A., Oberhansl, F., & Pham, H. N. H. (2025). Towards ML-KEM & ML-DSA on OpenTitan. *IEEE Symposium on Security and Privacy 2025*, 1–19. <https://doi.org/10.1109/sp61157.2025.00220> |
| **[OLUSHOLA-2026]** | Olushola, A., & Meenakshi, S. P. (2026). Design and implementation of an authenticated post-quantum session protocol using ML-KEM (Kyber), ML-DSA (Dilithium), and AES-256-GCM. *Frontiers in Physics*, 13. <https://doi.org/10.3389/fphy.2025.1723966> |
| **[SETYOWATI-2025]** | Setyowati, D., Rimbawa, H. A. D., & Wadjdi, A. F. (2025). Performance Evaluation of Hybrid TLS with ML-KEM-768 for Post-Quantum Secure MQTT in Mobile IIoT Systems. *IEEE ICCED 2025*, 1–5. <https://doi.org/10.1109/icced68324.2025.11324853> |
| **[AZARDERAKHSH-2025]** | Azarderakhsh, R., & Amiri Tehrani Zadeh, M. S. (2025). Integrating post-quantum cryptography (PQC) with quantum key distribution (QKD): performance, security, and practical challenges. *Proc. SPIE*. <https://doi.org/10.1117/12.3055954> |
| **[CHHETRI-2025]** | Chhetri, G., Somvanshi, S., & Hebli, P. (2025). Post-Quantum Cryptography and Quantum-Safe Security: A Comprehensive Survey. *arXiv*. <https://doi.org/10.48550/arxiv.2510.10436> |
| **[KARATSIOLIS-2025]** | Karatsiolis, E., Kiefer, F., & Krämer, J. (2025). Public Key Linting for ML-KEM and ML-DSA. In *Lecture Notes in Computer Science*, Springer (337–362). <https://doi.org/10.1007/978-3-032-01806-9_18> |
| **[OLZAK-2026]** | Olzak, T. (2026). Building Crypto Agility for the Post-Quantum Transition. ResearchGate preprint. <https://doi.org/10.13140/rg.2.2.31999.88487> |
| **[KUNTEGOWDA-2026]** | Kuntegowda, J. (2026). Quantum Meets Agile: Crypto-Agility for a Post-Quantum World. *SAE Technical Paper 2026-28-0127*. <https://doi.org/10.4271/2026-28-0127> |
| **[JENA-2025]** | Jena, J. (2025). The Quantum Security Deadline: Building Crypto-Agility Against ‘Harvest Now, Decrypt Later’ Threats. *European Journal of Computer Science and Information Technology*, 13(52), 35–52. <https://doi.org/10.37745/ejcsit.2013/vol13n523552> |
| **[CAMPBELL-2025]** | Campbell, R. (2025). Enterprise Migration to Post-Quantum Cryptography: Timeline Analysis and Strategic Frameworks. *Computers*, 15(1), 9. <https://doi.org/10.3390/computers15010009> |
| **[BLANCO-ROMERO-2026]** | Blanco-Romero, J., Almenares Mendoza, F., & García Rubio, C. (2026). On the Practical Feasibility of Harvest-Now, Decrypt-Later Attacks. *arXiv*. <https://doi.org/10.48550/arxiv.2603.01091> |
| **[KAGAI-2025]** | Kagai, F., Branch, P., & But, J. (2025). Harvest-Now, Decrypt-Later: A Temporal Cybersecurity Risk in the Quantum Transition. *Telecom*, 6(4), 100. <https://doi.org/10.3390/telecom6040100> |
| **[MASCELLI-2025]** | Mascelli, J., & Rodden, M. (2025). “Harvest Now Decrypt Later”: Examining Post-Quantum Cryptography and the Data Privacy Risks for Distributed Ledger Networks. *Finance and Economics Discussion Series 2025-093*, Federal Reserve. <https://doi.org/10.17016/feds.2025.093> |
| **[TOSUN-2025]** | Tosun, T., Oswald, E., & Savaş, E. (2025). Non-Profiled Higher-Order Side-Channel Attacks against Lattice-Based Post-Quantum Cryptography. *IACR Communications in Cryptology*, 2(3). <https://doi.org/10.62056/a0txl8n4e> |
| **[DOBIAS-2025]** | Dobiáš, P., Malina, L., & Hajný, J. (2025). Efficient unified architecture for post-quantum cryptography: combining Dilithium and Kyber. *PeerJ Computer Science*, 11, e2746. <https://doi.org/10.7717/peerj-cs.2746> |
| **[SHRIVASTAVA-2025]** | Shrivastava, R., Ratnala, C. P., & Puli, D. M. (2025). A Unified Hardware Accelerator for Fast Fourier Transform and Number Theoretic Transform. *IEEE ICASSP 2025*, 1–5. <https://doi.org/10.1109/icassp49660.2025.10889132> |
| **[GIDNEY-EKERA-2023]** | Gidney, C., & Ekerå, M. (2023). How to factor 2048-bit RSA integers in 8 hours with 20 million noisy qubits. *Quantum*, 5, 433. <https://doi.org/10.22331/q-2021-04-15-433> |

---

## 20.7 Citation conventions used across the handbook

- In-text citations use `[ID]` (e.g., `[NIST-FIPS-203]`).
- A claim that depends on multiple sources may cite several IDs separated by commas: `[NIST-FIPS-203, NIST-IR-8547]`.
- Direct quotations append page or section numbers where applicable: `[LT-PQC-GUIDELINES, §3.2.4]`.
- All hyperlinks were last verified on **2027-01-01**. Stale or moved targets must be flagged in the next document-control revision.
