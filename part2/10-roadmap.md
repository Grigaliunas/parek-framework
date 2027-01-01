---
title: "10 R – Road-mapping & Readiness Planning"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 10 R – Road-mapping & Readiness Planning

> **Purpose of this chapter** — translate the quantitative urgency produced in *§9 Assessment of Quantum Risk* into a resourced, dated and regulator-aligned action plan that delivers quantum resilience across the organisation's entire technology estate. The plan must satisfy the EU NIS-CG roadmap (2030 / 2035 phases) `[NIS-CG-PQC-ROADMAP]`, **binding Lithuanian milestones** (2027-05-01 / 2031-01-01 / 2036-01-01) `[LT-GOV-RES-185]`, `[LT-PQC-GUIDELINES]`, and — for US federal operators — the NIST accelerated transition schedule `[NIST-ALG-TRANSITION-2026]` (distinct from EU/LT law).

## 10.1 Scope and positioning

Road-mapping and readiness planning (the **R** in *P-A-R-E-K*) is the linchpin phase that turns analytical findings into concrete, executive-approved commitments. It spans three macro tasks:

1. **Prioritise** — decide which systems, business services and supply-chain partners move first, based on QARS scores, EU risk categories, the LT high-risk override and practical constraints.
2. **Plan** — build a realistic programme schedule with phased deployments, governance checkpoints and budget allocations.
3. **Prepare** — ensure that people, processes and technology are in place when execution starts (tooling, contracts, training, fallback strategies).

The output is a *single authoritative roadmap* that boards, regulators and suppliers can cite. Without it, migration efforts splinter into ad hoc projects that stall or overrun `[CAMPBELL-2025]`.

## 10.2 Key inputs

| Artefact | Source section | Description |
|----------|----------------|-------------|
| **CBOM inventory** | §8 | Machine-readable list of algorithms, keys and protocols per system |
| **QARS scores + LT high-risk flags** | §9 | Composite urgency rating + criteria 55.4.x triggers |
| **EU roadmap milestones** | `[NIS-CG-PQC-ROADMAP]` | *First steps* (inventory, planning, pilots); **2030** high-risk; **2035** medium-risk — organisations that missed the 2026 *first steps* window should run an **accelerated catch-up** (see §10.5.1) rather than skipping EU alignment |
| **Lithuanian PQC milestones** | `[LT-GOV-RES-185]`, `[LT-PQC-GUIDELINES]` | 2027-05-01 inventory + plans, 2031-01-01 hybrid/PQC in high-risk, 2036-01-01 PQC-only |
| **US federal crypto policy (if in scope)** | `[NIST-ALG-TRANSITION-2026]` | Accelerated deprecation/disallowance for federal systems — **not** a substitute for EU or LT deadlines |
| **Budget envelope** | CFO | Multi-year capital & operational funding ceiling |
| **Resource capacity** | HR / PMO | Available FTEs, external consultants, supplier bandwidth |

## 10.3 Process overview

```
┌───────────────┐   1   ┌──────────────────┐     2     ┌────────────────┐   3   ┌──────────────────┐
│  Risk & Asset │──►──►│  Prioritisation  │───►───►──►│  Road-map Plan  │──►──►│   Readiness Set   │
│  Intelligence │       └──────────────────┘           └────────────────┘       └──────────────────┘
   (§8 & §9)             (10.4)                           (10.5)                   (10.6)
```

Each arrow represents a *quality gate* — the roadmap cannot progress until the preceding artefacts are baseline-approved.

## 10.4 Step 1 — Prioritisation (4 weeks)

The goal is an **ordered backlog** of migration work-packages.

### 10.4.1 Segmentation

* **Risk bucket** — map QARS **≥ 0.65** to *high*, **0.35 ≤ QARS < 0.65** to *medium*, **< 0.35** to *low* (contiguous bands; no gap at 0.64–0.65).
* **LT system classification and PAREK floor** — an applicable system meeting criteria 55.4.1–55.4.5 is legally high-risk. Assets that inherit that documented flag receive the separate PAREK policy floor after base scoring (§9.3). Unassessed criteria remain pending, not negative.
* **Business criticality** — overlay impact tiers (mission-critical, regulatory, customer-facing, internal).
* **Dependency heat-map** — identify technical couplings (shared crypto libraries, common PKI roots, hardware modules).

### 10.4.2 Scoring matrix

Create a *Prioritisation Index (PI)* = `w_risk × QARS + w_imp × Impact + w_dep × Coupling`. Default weights 0.4 / 0.4 / 0.2 can be tuned in steering committee.

### 10.4.3 Pilot selection

Select at least one representative workload in each domain (web, mobile, embedded, data-at-rest) to validate migration playbooks. Early pilots should have:

* ≤ 10 k TPS (to limit blast radius)
* Dedicated dev-ops pipeline for rapid iteration
* Supportive product owner

## 10.5 Step 2 — Road-map planning (6 weeks)

This step converts the ordered backlog into a **multi-year, resource-levelled Gantt**.

### 10.5.1 Timeline alignment

Use **relative durations** from programme kick-off for green-field plans; anchor **binding LT dates** to `[LT-GOV-RES-185]`. EU *first steps* are expressed as catch-up work for entities starting in **2027** who did not complete the 2026 inventory window.

| Milestone | Typical duration (from kick-off) | EU target `[NIS-CG-PQC-ROADMAP]` | LT target `[LT-GOV-RES-185]` | Notes |
|-----------|----------------------------------|----------------------------------|------------------------------|-------|
| **Inventory baseline + CBOM lock** | Months 0–4 (accelerated) | *First steps* (catch-up if 2026 missed) | **2027-05-01** (binding) | Lock CBOM scope + LT inventory mapping. |
| **Pilot migrations live** | Months 3–6 | Part of *first steps* | – | Telemetry & rollback in place. |
| **National PQC plan submitted to NKSC** | Month 4 | – | **2027-05-01** | LT essential/important subjects. |
| **High-risk systems PQC/hybrid** | Per §9 backlog | 2030-12-31 | **2031-01-01** | LT deadline binding; 6-month local buffer optional. |
| **Quantum-safe by default (new software)** | Ongoing from month 6 | 2030-12-31 | – | For US federal scope: align new deployments with `[NIST-ALG-TRANSITION-2026]` (ECC < 384-bit *deprecated* now; disallowance phases below). |
| **Medium-risk systems PQC-ready** | Tail of programme | 2035-12-31 | – | Contingent buffer. |
| **PQC-only across estate (no legacy PK schemes)** | Programme close | – | **2036-01-01** | LT binding; EU medium-risk horizon 2035. |

#### Accelerated catch-up plan (LT essential / important, status 1 January 2027)

Entities supervised under NKSC that have **not** yet locked inventory should execute this **minimum** sequence targeting **`2027-05-01`** `[LT-GOV-RES-185]`:

1. **Weeks 1–2** — Stand up CBOM ingest (§8), seed `templates/inventory-template.csv`, assign asset owners.
2. **Weeks 2–6** — Parallel discovery (§8.2 steps 1–4); weekly coverage review until ≥ 95 %.
3. **Weeks 4–8** — Run `scripts/qars_calc.py` / Stage A; freeze LT high-risk list.
4. **Weeks 6–10** — Draft national PQC plan; steering sign-off.
5. **By 2027-05-01** — Submit plan + locked inventory to NKSC; pass G1 (§8.4).

#### NIST accelerated schedule (US federal reference only)

Where `[NIST-ALG-TRANSITION-2026]` applies, map internal deprecation gates separately from LT/EU law:

| Class | Deprecated | Disallowed (typical) |
|-------|------------|----------------------|
| ECC **< 384** bit | Effective immediately | After **2027-12-31** |
| RSA and ECC **≥ 384** bit | After **2028-12-31** | After **2032-12-31** (general classical PK disallowance) |
| Approved **hybrid / composite** schemes | Allowed during transition | Exception to naive "PQC-only" cut-overs when composites are approved |

> *Rationale* — buffer dates absorb supplier slippage, new standard releases (FIPS 206, HQC FIPS), and geopolitical disruptions. **LT and EU dates remain legally binding** for in-scope Lithuanian and NIS2 entities regardless of US federal phasing.

### 10.5.2 Work-package design

Break down migrations into **Epics** (e.g., *TLS Stack Upgrade*) and **Stories** (e.g., *enable hybrid X25519MLKEM768 in nginx 1.29 per `[IETF-RFC-10024]` hybrid key-share group*). Attach:

* Definition of Done (test cases, security sign-off)
* Estimated story points & duration
* Owner team and SME reviewers
* Mapping to the LT high-risk system register where applicable

### 10.5.3 Capacity & cost modelling

* **FTE mapping** — match story points to sprint velocity.
* **External spend** — licences, new HSMs (FIPS 140-3 PQC-capable), PKI vouchers, test-bed cloud costs.
* **Contingency reserve** — 15 % of total CapEx based on Monte Carlo simulation of schedule risk; sensitivity-tested across `T_threat` scenarios in §9.7.

### 10.5.4 Governance calendar

Publish quarterly steering reviews and monthly working-group checkpoints. Each high-risk migration has a *go/no-go gate* with rollback cut-off defined.

## 10.6 Step 3 — Readiness preparation (ongoing)

### 10.6.1 Supplier alignment

* Embed *PQC-ready* clause requiring CBOM + DSSE attestation with FIPS-cert IDs by **2028-12-31** for high-risk Tier 1 contracts.
* Apply the *PQC-ready procurement* principles defined in `[LT-PQC-GUIDELINES, §3.2.6]`: deployment of standardised PQC algorithms, configuration-level crypto agility and hybrid support throughout the transition.
* Incentivise via payment milestones — 10 % retainage until PQC compliance confirmed.

### 10.6.2 Toolchain hardening

| Tool category | Minimum capability |
|---------------|--------------------|
| **CI/CD scanner** | Detect lattice or hash-based algorithm support; block RSA-2048 certs in new pipelines. |
| **Traffic analyser** | Real-time handshake cipher-suite telemetry incl. hybrid groups (`X25519MLKEM768`, `[IETF-RFC-10024]`). |
| **HSM firmware** | Supports ML-KEM-768/1024, ML-DSA-65/87, SLH-DSA — and FN-DSA when FIPS 206 finalises. |
| **TLS/HTTP libraries** | OpenSSL 3.5 LTS or equivalent with native ML-KEM/ML-DSA/SLH-DSA `[OPENSSL-3.5]`. |
| **Code-signing chain** | ML-DSA via Sigstore Cosign; hybrid certificates per IETF LAMPS where bridging is required. |

### 10.6.3 Skills uplift

Deliver a role-based training matrix:

* **Dev-ops** — PQC libraries, hybrid handshake patterns, OQS provider migration to OpenSSL 3.5 (2-day workshop).
* **IT Ops** — firmware-signing, key rotation, HSM PQC profiles (1-day lab).
* **Risk officers** — QARS methodology, LT high-risk override, reporting dashboard (webinar + playbook).
* **Procurement** — *PQC-ready* clause language and supplier-questionnaire usage from `[LT-PQC-GUIDELINES, Annex 2]`.

### 10.6.4 Fallback planning

Run *table-top exercises* for:

1. PQC handshake failure in production causing 5xx spike.
2. Upstream library CVE requiring emergency algorithm swap (e.g., a real lattice break — fall back to HQC and SLH-DSA).
3. Supplier unable to deliver CBOM by contractual date.

Each scenario results in a *response run-book* with RACI mapping and MTTR target.

## 10.7 Outputs and deliverables

* **Master roadmap** (interactive Gantt or Kanban) stored in PMO repository.
* **Budget & resource plan** linked to finance system cost centres.
* **Supplier tracker** — contract ID, CBOM status, PQC clause compliance.
* **Risk-adjusted timeline** — spreadsheet showing QARS, PI and planned migration date per asset.
* **LT national PQC plan** — combined output for NKSC submission by **2027-05-01** `[LT-GOV-RES-185]`.

All deliverables version via Git (for content) and SharePoint/Confluence (for presentation decks). Use semantic version tags (e.g., `roadmap-v1.1.0`) to sync with Document Control.

## 10.8 Quality gates & KPIs

Quality gates match §7.7 (do not use alternate labels such as “pilot go-live” for G2).

| Gate | Artefacts required | Approver | KPI / trigger |
|------|--------------------|----------|---------------|
| **G1 — Inventory readiness (P → A)** | CBOM baseline, gap register, LT inventory mapping; CAPA for coverage gaps | CISO (Asset-Inventory Lead) (+ NKSC liaison) | **P-1** < 95 % without approved exception |
| **G2 — QARS sign-off (A → R)** | Signed QARS registry / heatmap; anomaly re-score log | CISO | **A-1** burndown off trend; coverage < 90 % scored |
| **G3 — Production / migration readiness (R → E)** | Budget approval; test report; validated rollback; supplier HSM certs as applicable | CISO, CIO, CFO | **R-1** slip > 15 days; migration gate blocked |
| **G4 — Governance loop closure (K)** | KPI trend green 3 months **or** wave-closure attestation; board pack | CGO / CISO; Board informed | **K-2** MTTR-C breach; sustained **K-1** > 0 |

KPIs track *Predictability* (variance vs. baseline), *Quality* (defects, CVEs), and *Crypto-compliance* (% PQC certs).

## 10.9 Common pitfalls & how to avoid them

1. **Over-reliance on vendor roadmaps** — mitigate by testing open-source PQC libraries (OpenSSL 3.5, OQS, BoringSSL forks) in parallel `[OPENSSL-3.5]`.
2. **Ignoring hidden dependencies** (e.g., SSO tokens signed with RSA) — mandate *dependency graph export* before migration.
3. **Resource starvation** during long tail of low-risk systems — secure multi-year budget with ring-fenced FTEs.
4. **One-shot big-bang migrations** — favour *incremental hybrid* roll-outs with fast rollback `[OLZAK-2026, CAMPBELL-2025]`.
5. **Missing the LT 2027-05-01 inventory deadline** — execute §10.5.1 catch-up; schedule a CAP if coverage trend forecasts a slip `[LT-GOV-RES-185]`.
6. **Conflating NIST federal dates with LT/EU law** — maintain separate columns in the master roadmap.
7. **Communication gaps** — publish monthly progress dashboards to executives and teams.

## 10.10 References

This chapter cites: `[NIS-CG-PQC-ROADMAP]`, `[EC-REC-2024-1101]`, `[LT-PQC-GUIDELINES]`, `[LT-GOV-RES-185]`, `[LT-CRYPTO-INVENTORY-GAIRES]`, `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-FIPS-206-DRAFT]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-SP-1800-38B]`, `[NIST-SP-1800-38C]`, `[OPENSSL-3.5]`, `[IETF-RFC-10024]`, `[CAMPBELL-2025]`, `[OLZAK-2026]`, `[TNO-PQC-HANDBOOK-2]`. Full entries in §20.
