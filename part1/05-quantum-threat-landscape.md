---
title: "5 Quantum Threat Landscape"
authors: PAREK Editorial Team
revision: 0.3
date: 2027-01-01
---

# 5 Quantum Threat Landscape

> **Purpose of this chapter** — present an evidence-based assessment of how, when and why quantum computing threatens today's cryptographic defences, and establish the urgency that underpins every subsequent stage of the PAREK Framework.

## 5.1 Executive overview

A new generation of **cryptographically relevant quantum computers (CRQC)** threatens to break RSA and elliptic-curve public-key cryptography and to weaken some symmetric primitives. As of **January 2027** no public CRQC demonstration exists, but vendor roadmaps (especially IBM's 2025 Loon/Nighthawk announcements `[IBM-LOON-2025, IBM-ROADMAP-2025]`) show steady progress on the missing piece — *high-throughput quantum error correction with logical qubits*. Combined with HNDL behaviour, this means organisations must complete most of their PQC transition **well before 2035** to avoid both data exposure and regulatory sanction.

Key messages:

* IBM's 2025 update introduced the **Nighthawk** processor (120 qubits, 218 next-generation tunable couplers) and the **Loon** experimental processor that integrates the hardware components needed for fault-tolerant quantum computing for the first time `[IBM-LOON-2025]`. The roadmap targets **Kookaburra (2026)** as the first QEC-enabled module, **Cockatoo (2027)** to entangle two QEC modules, **Starling (2029)** as the first large-scale FTQC system (200 logical qubits, ~100M gates) and **Blue Jay (2033)** with order-of-magnitude scaling `[IBM-ROADMAP-2025]`.
* Expert-elicitation studies (Global Risk Institute *Quantum Threat Timeline 2024 & 2025*) put the median arrival of a CRQC capable of breaking RSA-2048 in the **early-to-mid 2030s**, with a 10 % probability of CRQC **before 2030** `[GRI-2024, GRI-2025]`.
* Real-world HNDL behaviour is now extensively documented across sectors `[KAGAI-2025, BLANCO-ROMERO-2026, MASCELLI-2025, JENA-2025]`.
* Regulators have moved from guidance to **mandatory, dated milestones**: the EU NIS-CG Roadmap (2026/2030/2035) `[NIS-CG-PQC-ROADMAP]`, Lithuania's **Government Resolution No. 185** (2026-03-25) milestones (2027-05-01 / 2031-01-01 / 2036-01-01) `[LT-GOV-RES-185]`, NIST's accelerated algorithm transition schedule (2026-12-30) `[NIST-ALG-TRANSITION-2026]`, US OMB M-23-02 + NSA CNSA 2.0 `[NSA-CNSA-2.0]`, and the Europol Quantum Safe Financial Forum `[EUROPOL-QSFF-2025]`.

The remainder of this chapter unpacks these trends and quantifies the residual uncertainty.

---

## 5.2 From laboratory curiosity to CRQC

A CRQC is not just a bigger quantum processor; it must combine **millions of physical qubits**, fast classical co-processing and robust quantum error correction (QEC) to implement Shor's algorithm at scale. The consensus path involves:

1. **Hardware scaling** — IBM's 156-qubit *Heron R2* (2024) followed by *Nighthawk* (2025, 120 qubits with denser connectivity) and *Loon* (2025), the first to combine multi-layer routing on chip, c-couplers and fast qubit-reset circuits in one vehicle `[IBM-LOON-2025, IBM-ROADMAP-2025]`.
2. **Error-correction breakthroughs** — low-overhead bivariate-bicycle (BB) and LDPC codes plus lattice surgery, lowering logical-to-physical ratios; *Kookaburra* (2026) is targeted as the first QEC-enabled module that stores a logical qubit and a logical processing unit `[IBM-ROADMAP-2025]`.
3. **Interconnects & parallelism** — c-couplers and photonic links between cryostats; *Cockatoo* (2027) is to demonstrate entanglement between two QEC modules.

Resource-estimation papers `[GIDNEY-EKERA-2023]` suggest breaking RSA-2048 needs ~20 M physical qubits running for ~8 hours at 10⁻³ physical error rates. The delta between current prototypes and this target continues to shrink by **1–2 orders of magnitude per year**, with the bottleneck shifting from gate count to logical-qubit overhead.

## 5.3 Threat-timeline projections

### 5.3.1 Survey-based forecasts

The Global Risk Institute's *2024 Quantum Threat Timeline* surveyed 32 experts across academia and industry. Aggregated probabilities `[GRI-2024]`:

* 10 % probability of CRQC by **2029**
* 50 % probability by **2033–2035**
* 90 % probability by **2039–2040**

The *2025 Executive Perspective* report, focusing on financial-sector CISOs, finds that **one-third of respondents shortened their internal "must-migrate-by" date by 2 years** compared with 2023 `[GRI-2025]`.

### 5.3.2 Engineering-trend extrapolation

IBM's roadmap continues to show qubit-count doublings on a roughly two-year cadence and, more importantly, an explicit *logical-qubit* growth curve from the Kookaburra (1 logical qubit) → Cockatoo (a few) → Starling (200) → Blue Jay (~2 000) sequence `[IBM-ROADMAP-2025]`. While *hardware alone is not destiny*, software stack and cryogenics must co-evolve; sustained venture and government funding in 2024–2025 indicates market capacity to close those gaps.

## 5.4 Harvest-now-decrypt-later evidence

Recent peer-reviewed work formalises HNDL as a *temporal cybersecurity risk* `[KAGAI-2025]` and demonstrates its **practical feasibility** today `[BLANCO-ROMERO-2026]`. The U.S. Federal Reserve has documented HNDL exposure for distributed-ledger networks `[MASCELLI-2025]`; the same model applies to long-lived TLS captures, VPN archives and signed firmware. *Confidentiality lifetimes* — particularly in finance, healthcare and national security — routinely exceed 25 years, **bridging the gap to plausible CRQC dates** even under the most cautious GRI timeline.

## 5.5 Regulatory accelerants

| Jurisdiction | Mandate | Deadline |
| ------------ | ------- | -------- |
| **United States — NSS** `[NSA-CNSA-2.0]` | CNSA 2.0: software/firmware signing prefer 2025 → exclusive 2030; networking prefer 2026 → exclusive 2030; OS prefer 2027 → exclusive 2033; web/cloud prefer 2025 → exclusive 2033; all NSS quantum-resistant by 2035. | 2025–2035 |
| **United States — NIST transition** `[NIST-ALG-TRANSITION-2026]` | Accelerated schedule: ECC < 384 bits disallowed for new use after 2027-12-31; RSA / ≥384-bit curves deprecated after 2028-12-31; general disallowance planned after 2032-12-31; classical keys permitted as one input to approved composite/hybrid schemes. Supersedes IR 8547 dates. | 2027–2032 |
| **European Union — NIS-CG Roadmap** `[NIS-CG-PQC-ROADMAP]` | National PQC roadmaps + inventories + pilots → high-risk migrated → medium-risk migrated. | 2026 / 2030 / 2035 |
| **Lithuania — Resolution No. 185** `[LT-GOV-RES-185]` | Inventory + plans → hybrid/PQC in high-risk → PQC-only across the board (KAM/NKSC guidelines operationalise). | 2027-05-01 / 2031-01-01 / 2036-01-01 |
| **Global finance — Europol QSFF** `[EUROPOL-QSFF-2025]` | "Prepare now"; expectation that ECB/EBA absorb PQC into DORA RTS. | 2025 onwards |

NIST cemented the algorithm baseline in August 2024 with **FIPS 203 (ML-KEM), 204 (ML-DSA) and 205 (SLH-DSA)** `[NIST-FIPS-203, NIST-FIPS-204, NIST-FIPS-205]`. In March 2025, NIST selected **HQC** as a code-based KEM backup `[NIST-IR-8545]`; **FIPS 206 (FN-DSA / Falcon)** remains *in development* `[NIST-FIPS-206-DRAFT]`. On **2026-12-30**, NIST announced an **accelerated cryptographic algorithm transition schedule** `[NIST-ALG-TRANSITION-2026]` that supersedes IR 8547 for federal transition dates.

## 5.6 Sector-specific impact analysis

### 5.6.1 Finance

* Long retention (KYC, trade archives) + high target value ⇒ migration priority.
* Hybrid TLS 1.3 (e.g., **X25519MLKEM768** per RFC 10024) is the interim default in OpenSSL 3.5 and most major browsers `[OPENSSL-3.5, IETF-RFC-10024]`.
* DORA-driven testing is converging with PQC roll-outs.

### 5.6.2 Healthcare

* Patient records may need **70-year confidentiality** windows.
* Medical devices often lack firmware-update paths; hardware refresh cycles must accelerate, with stateful hash-based signatures (LMS/XMSS) considered for legacy bootloaders `[NIST-SP-800-208]`.

### 5.6.3 Critical infrastructure / OT

* Industrial control protocols (OPC UA, DNP3) historically weak on crypto; retrofit costs high.
* Quantum risk now intersects safety risk — regulator scrutiny is rising and lines up with the Lithuanian high-risk-system criteria 55.4.1–55.4.5 `[LT-PQC-GUIDELINES, Annex 1]`.

### 5.6.4 5G, IoT and constrained devices

* Empirical work shows ML-KEM-512 outperforms ECDH on subscriber-identity encryption in 5G `[KHAN-2025]`, and that ML-KEM/ML-DSA can run on resource-constrained MCUs with careful optimisation `[NI-2025, TOUFIK-2026, ABDULRAHMAN-2025, SETYOWATI-2025]`.

## 5.7 Risk quantification models

### 5.7.1 Mosca inequality

`T_shelf-life + T_migration > T_threat ⇒ exposure`

* `T_shelf-life` — required confidentiality window (years)
* `T_migration` — time to complete PQC rollout (years)
* `T_threat` — forecast years until CRQC

Example: with a 10-year confidentiality requirement (`T_shelf-life = 10`), a 7-year migration horizon (`T_migration = 7`), and a conservative `T_threat = 9` years, Mosca gives `10 + 7 = 17 > 9` — the organisation is **already exposed** under the HNDL inequality, not merely "two years from needing to start". Catch-up inventory work for Lithuania must still meet the **2027-05-01** deadline under Resolution No. 185 `[LT-GOV-RES-185]`.

### 5.7.2 Quantum-Adjusted Risk Score (QARS)

Section 9 formalises the canonical QARS formula (aligned with `scripts/qars_calc.py` and pqc.lt): time ratios `T_shelf-life/T_threat` and `T_migration/T_buffer` with caps, weighted sum, clamp to [0,1], then a separate **PAREK policy floor at 0.65** when the applicable system meets any Lithuanian high-risk criterion. This is applied **after** base scoring, not a statutory numeric threshold or an additive override. An unknown classification does not establish a final policy score (see §9.3).

## 5.8 Emerging technical countermeasures

1. **Hybrid key exchange** — **RFC 10024** (August 2026) defines **X25519MLKEM768**, **SecP256r1MLKEM768** and **SecP384r1MLKEM1024** for TLS 1.3; widely deployed via OpenSSL 3.5 LTS `[IETF-RFC-10024, OPENSSL-3.5]`.
2. **Hash-based signatures** — SLH-DSA (FIPS 205) for firmware where statelessness matters; stateful LMS/XMSS where strict counter management is feasible `[NIST-SP-800-208]`.
3. **Quantum-resistant VPNs** — WireGuard and IKEv2 forks with ML-KEM, in pilots at European research and defence networks.
4. **Hardware crypto-agility** — HSM vendors target FIPS 203 Level 3 by 2026; OpenTitan reference implementations show open-source feasibility `[ABDULRAHMAN-2025]`.
5. **PQC + QKD bridging** — Toshiba's 2026 PQC bridging solution links geographically separated QKD networks via post-quantum tunnels, illustrating how PAREK can complement QKD where physics, not policy, is the limit `[TOSHIBA-PQC-BRIDGE-2026, AZARDERAKHSH-2025]`.

## 5.9 Uncertainty and accelerating factors

| Factor | Might **accelerate** CRQC | Might **delay** CRQC |
| ------ | ------------------------- | -------------------- |
| Error-correction code advances | LDPC-surface and BB-code hybrids | Diminishing returns in code discovery |
| Venture & state funding | Sustained VC + state moonshot funding (US, CN, EU) | Investment winter |
| Geopolitical pressure | Export controls speeding domestic R&D | Cryogenic supply-chain bottlenecks |
| Hardware yields | Photonic interconnect yields improve | Wafer-yield issues at million-qubit scale |

**Scenario planning** (Appendix B) explores a "Fast-Track" case (CRQC = 2029) and "Delayed" case (CRQC = 2040) to stress-test organisational roadmaps.

## 5.10 Key takeaways for PAREK implementation

1. **Start now** — with the calendar at 2027, entities that missed earlier EU "first steps" must **catch up immediately**; Lithuanian essential subjects face a binding **2027-05-01** inventory and plan deadline under Resolution No. 185 `[LT-GOV-RES-185, NIS-CG-PQC-ROADMAP]`.
2. **Assume shrinkage in threat horizon** — treat 2030 as plausible worst-case, not aspirational.
3. **Focus on data longevity** — prioritise assets whose confidentiality window extends past 2035; this is also how the Lithuanian "high-risk" classification works.
4. **Engage suppliers early** — apply the *PQC-ready* procurement principle defined in `[LT-PQC-GUIDELINES, §3.2.6]` and §13 of this handbook.
5. **Invest in crypto-agility** — architectures that hot-swap algorithms and parameters mitigate uncertainty `[NIST-CSWP-39, OLZAK-2026, KUNTEGOWDA-2026]`.

## 5.11 References

This chapter cites: `[GRI-2024]`, `[GRI-2025]`, `[IBM-LOON-2025]`, `[IBM-ROADMAP-2025]`, `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-FIPS-206-DRAFT]`, `[NIST-IR-8545]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-SP-800-208]`, `[NIST-CSWP-39]`, `[NSA-CNSA-2.0]`, `[NIS-CG-PQC-ROADMAP]`, `[LT-GOV-RES-185]`, `[LT-PQC-GUIDELINES]`, `[OPENSSL-3.5]`, `[IETF-RFC-10024]`, `[GIDNEY-EKERA-2023]`, `[KAGAI-2025]`, `[BLANCO-ROMERO-2026]`, `[MASCELLI-2025]`, `[JENA-2025]`, `[KHAN-2025]`, `[NI-2025]`, `[TOUFIK-2026]`, `[ABDULRAHMAN-2025]`, `[SETYOWATI-2025]`, `[OLZAK-2026]`, `[KUNTEGOWDA-2026]`, `[AZARDERAKHSH-2025]`, `[TOSHIBA-PQC-BRIDGE-2026]`, `[EUROPOL-QSFF-2025]`. Full entries in §20.
