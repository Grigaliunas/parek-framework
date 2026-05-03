---
title: "10 R – Road-mapping & Readiness Planning"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 10 R – Road-mapping & Readiness Planning

> **Purpose of this chapter** — translate the quantitative urgency produced in *§9 Assessment of Quantum Risk* into a resourced, dated and regulator-aligned action plan that delivers quantum resilience across the organisation's entire technology estate. The plan must satisfy both the EU NIS-CG roadmap (2026 / 2030 / 2035) `[NIS-CG-PQC-ROADMAP]` and the binding Lithuanian milestones (2027-05-01 / 2031-01-01 / 2036-01-01) `[LT-PQC-GUIDELINES]`.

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
| **EU roadmap milestones** | `[NIS-CG-PQC-ROADMAP]` | 2026 first steps, 2030 high-risk, 2035 medium-risk |
| **Lithuanian PQC milestones** | `[LT-PQC-GUIDELINES]` | 2027-05-01 inventory + plans, 2031-01-01 hybrid/PQC in high-risk, 2036-01-01 PQC-only |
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

* **Risk bucket** — map QARS ≥ 0.65 to *high*, 0.35–0.64 to *medium*, < 0.35 to *low*.
* **LT high-risk override** — every asset flagged under criteria 55.4.1–55.4.5 is forced to *high* irrespective of QARS_linear.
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

| Milestone | EU target `[NIS-CG-PQC-ROADMAP]` | LT target `[LT-PQC-GUIDELINES]` | Local target | Notes |
|-----------|----------------------------------|---------------------------------|--------------|-------|
| **Inventory baseline** | 2026-12-31 | 2027-05-01 | 2026-12-31 | Lock CBOM scope + LT inventory mapping. |
| **Pilot migrations live** | 2026-12-31 | – | 2026-11-30 | Telemetry & rollback in place. |
| **National PQC plan submitted to NKSC** | – | 2027-05-01 | 2027-03-31 | For LT essential cybersecurity subjects. |
| **High-risk systems PQC/hybrid** | 2030-12-31 | 2031-01-01 | 2030-06-30 | 6-month buffer for audit; the LT deadline is binding. |
| **Quantum-safe by default for new software** | 2030-12-31 | – | 2029-12-31 | Aligned with NIST IR 8547 *deprecated* state for legacy schemes. |
| **Medium-risk systems PQC-ready** | 2035-12-31 | – | 2035-06-30 | Contingent buffer. |
| **PQC-only across all systems (no legacy PK schemes)** | – | 2036-01-01 | 2035-12-31 | Aligns with NIST IR 8547 *disallowed* phase. |

> *Rationale* — buffer dates absorb supplier slippage, new standard releases (FIPS 206, HQC FIPS), and geopolitical disruptions.

### 10.5.2 Work-package design

Break down migrations into **Epics** (e.g., *TLS Stack Upgrade*) and **Stories** (e.g., *enable hybrid X25519MLKEM768 in nginx 1.29*). Attach:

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
| **Traffic analyser** | Real-time handshake cipher-suite telemetry incl. hybrid groups (`X25519MLKEM768`). |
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
* **LT national PQC plan** — combined output for NKSC submission by 2027-05-01.

All deliverables version via Git (for content) and SharePoint/Confluence (for presentation decks). Use semantic version tags (e.g., `roadmap-v1.1.0`) to sync with Document Control.

## 10.8 Quality gates & KPIs

| Gate | Artefacts required | Approver | KPI trigger |
|------|--------------------|----------|-------------|
| **G1 — Inventory lock** | CBOM freeze, gap register, LT inventory mapping | CISO (+ NKSC liaison) | < 95 % asset coverage |
| **G2 — Pilot go-live** | Run-book, rollback plan, test report | Head of Ops | Error rate > 0.1 % |
| **G3 — High-risk cut-over** | External audit attestation; LT 55.4.x override list closed | Regulator liaison | Audit finding severity > medium |
| **G4 — Programme closure** | Lessons-learned report, metrics dashboard, PQC-only attestation | Board | MTTR-C > 30 days |

KPIs track *Predictability* (variance vs. baseline), *Quality* (defects, CVEs), and *Crypto-compliance* (% PQC certs).

## 10.9 Common pitfalls & how to avoid them

1. **Over-reliance on vendor roadmaps** — mitigate by testing open-source PQC libraries (OpenSSL 3.5, OQS, BoringSSL forks) in parallel `[OPENSSL-3.5]`.
2. **Ignoring hidden dependencies** (e.g., SSO tokens signed with RSA) — mandate *dependency graph export* before migration.
3. **Resource starvation** during long tail of low-risk systems — secure multi-year budget with ring-fenced FTEs.
4. **One-shot big-bang migrations** — favour *incremental hybrid* roll-outs with fast rollback `[OLZAK-2026, CAMPBELL-2025]`.
5. **Missing the LT 2027-05-01 inventory deadline** — schedule a CAP at any point inventory-coverage trend forecasts a slip.
6. **Communication gaps** — publish monthly progress dashboards to executives and teams.

## 10.10 References

This chapter cites: `[NIS-CG-PQC-ROADMAP]`, `[EC-REC-2024-1101]`, `[LT-PQC-GUIDELINES]`, `[LT-CRYPTO-INVENTORY-GAIRES]`, `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-FIPS-206-DRAFT]`, `[NIST-IR-8547]`, `[NIST-SP-1800-38B]`, `[NIST-SP-1800-38C]`, `[OPENSSL-3.5]`, `[CAMPBELL-2025]`, `[OLZAK-2026]`, `[TNO-PQC-HANDBOOK-2]`. Full entries in §20.
