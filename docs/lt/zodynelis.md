# PAREK ir PQC žodynėlis (LT ↔ EN)

Trumpas lietuvių–anglų terminų sąrašas, suderintas su [pqc.lt](https://www.pqc.lt/) ir vadovo skyriumi [`part3/17-glossary.md`](../../part3/17-glossary.md). Skirtas praktikams, pirkimams ir tiekėjų komunikacijai.

| Lietuviškas terminas | Angliškas terminas / trumpa pastaba |
| -------------------- | ----------------------------------- |
| **PAREK** | Five-stage EU PQC transition framework (P inventorizacija, A rizikos vertinimas, R kelrodis, E vykdymas, K raktų valdymas) |
| **Postkvantinė kriptografija (PQC)** | Post-Quantum Cryptography — algoritmai, laikomi atspariais kvantiniam priešininkui |
| **QARS (kvantiniu požiūriu pakoreguotas rizikos balas)** | Quantum-Adjusted Risk Score — sudėtinis prioritetų balas (žema / vidutinė / aukšta) |
| **CBOM (kriptografijos medžiagų sąrašas)** | Cryptography Bill of Materials — mašininis algoritmų, raktų ir modulių inventorius (CycloneDX) |
| **SBOM (programinės įrangos medžiagų sąrašas)** | Software Bill of Materials — programinių komponentų sąrašas (CRA reikalavimas) |
| **CRQC (kriptografiškai aktualus kvantinis kompiuteris)** | Cryptographically Relevant Quantum Computer — pajėgus sulaužyti praktinio ilgio RSA / ECC |
| **HNDL (kaupti dabar, iššifruoti vėliau)** | Harvest-Now-Decrypt-Later — šiandieniniai šifruoti duomenys saugomi iššifravimui po CRQC |
| **ML-KEM** | Module-Lattice-based Key-Encapsulation Mechanism — NIST FIPS 203 (buv. Kyber) |
| **ML-DSA** | Module-Lattice-based Digital Signature Algorithm — NIST FIPS 204 (buv. Dilithium) |
| **SLH-DSA** | Stateless Hash-Based Digital Signature Algorithm — NIST FIPS 205 (buv. SPHINCS+) |
| **HQC** | Hamming Quasi-Cyclic — kodais grįstas KEM, NIST atsarginis ML-KEM mechanizmas |
| **FN-DSA** | FFT NTRU-Lattice Digital Signature Algorithm — FIPS 206 rengiamas (buv. Falcon) |
| **Hibridinis raktų apsikeitimas** | Hybrid key exchange — klasikinis ir postkvantinis KEM derinys bendrai paslapčiai |
| **Kriptografinis agilumas** | Crypto-agility — gebėjimas keisti algoritmus su minimaliu poveikiu sistemai |
| **Inventorizacija** | Inventory — kriptografijos turtų, algoritmų ir priklausomybių registravimas |
| **Aukštos rizikos sistema** | High-risk system — LT kriterijai 55.4.1–55.4.5 (aukšta kvantinė rizika) |
| **Hibridiniai sprendimai** | Hybrid solutions — klasikinių ir PQC mechanizmų derinys pereinamuoju laikotarpiu |
| **NKSC** | Nacionalinis kibernetinio saugumo centras — National Cyber Security Centre (prie KAM) |
| **KAM** | Krašto apsaugos ministerija — Ministry of National Defence (PQC perėjimo koordinatorius) |
| **NIS2** | Directive (EU) 2022/2555 — bendras ES kibernetinio saugumo lygis |
| **DORA** | Digital Operational Resilience Act (EU) 2022/2554 — finansų sektoriaus IRT atsparumas |
| **CRA** | Cyber Resilience Act (EU) 2024/2847 — skaitmeninių produktų kibernetinis atsparumas |
| **eIDAS 2** | Regulation (EU) 2024/1183 — Europos skaitmeninės tapatybės sistema |
| **Vyriausybės nutarimas Nr. 185** | Government Resolution No. 185 (2026-03-25) — privalomi LT PQC terminai |
| **Kvantinė rizika** | Quantum risk — CRQC ir HNDL grėsmių poveikis duomenims ir paslaugoms |
| **Migracija į PQC** | PQC migration — perėjimas nuo pažeidžiamų algoritmų prie postkvantinių |
| **Kelrodis** | Roadmap — etapinis pasirengimo ir diegimo planas |
| **Raktų valdymas** | Key governance — raktų gyvavimo ciklo procesai ir kontrolė |
| **Tiekėjų CBOM / pirkimai** | Supply-chain CBOM / procurement — PQC reikalavimai sutartyse ir tiekėjų ataskaitose |
| **Mosca nelygybė** | Mosca inequality — T_shelf + T_migration palyginti su T_threat |
| **Kvantui saugus TLS** | Quantum-safe TLS — pvz. hibridinė grupė X25519MLKEM768 (RFC 10024) |
| **ENISA** | European Union Agency for Cybersecurity — ES kibernetinio saugumo agentūra |
| **NIST** | National Institute of Standards and Technology — JAV PQC standartų institucija |
| **FIPS 203 / 204 / 205** | Oficialūs NIST PQC standartai ML-KEM, ML-DSA, SLH-DSA |
| **Esminis kibernetinio saugumo subjektas** | Essential cybersecurity subject — LT / NIS2 esminių subjektų kategorija |
| **PQC-ready pirkimas** | PQC-ready procurement — konfigūracinis agilumas, hibridas ir tiekėjo PQC kelrodis |

## Kaip naudoti

- Dokumentuose ir sutartyse pirmiausia rašykite lietuvišką terminą, o pirmą kartą skliaustuose — anglišką santrumpą.
- CBOM ir SBOM nelaikykite sinonimais. SBOM apima programinius komponentus. CBOM — kriptografinius turtus.
- Algoritmų pavadinimuose naudokite galutines NIST formas (ML-KEM, ML-DSA, SLH-DSA), o ne projekto vardus (Kyber, Dilithium, SPHINCS+).
