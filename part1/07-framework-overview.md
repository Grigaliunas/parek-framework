---
title: "7 Framework Overview"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 7 Framework Overview

> **Purpose of this chapter** — give readers a *one-stop* visual and narrative tour of the PAREK Framework, explaining how its five stages interlock, what artefacts they exchange, and how the cycle repeats to deliver continuous crypto-agility. Aligned with `[NIS-CG-PQC-ROADMAP]`, `[ETSI-TR-104-016]` and `[LT-PQC-GUIDELINES]`.


## 7.1  At‑a‑glance diagram

```
┌────────┐   Discover     ┌─────────────┐   Quantify     ┌───────────┐   Plan     ┌─────────┐  Deploy     ┌────────────┐  Monitor
│   P    │──────────────►│      A      │──────────────►│     R     │──────────►│    E    │────────────►│      K     │──┐
│ Asset  │   CBOM JSON    │  Risk Score │   QARS heatmap │ Road-map  │  Gantt      │ Migration│  Telemetry   │  Metrics   │  │
│  Inv   │◄──────────────│             │◄──────────────│           │◄──────────│          │◄────────────│           │◄─┘
└────────┘   Gaps & todo   └─────────────┘   Feedback     └───────────┘  Budget     └─────────┘  Incidents   └────────────┘
```

*Figure 1 – PAREK Framework life‑cycle (high‑level data flow)*


## 7.2  Stage synopses

### 7.2.1  **P – Post‑Quantum Asset & Algorithm Inventory**

*Goal* – create a machine‑readable **Cryptography Bill of Materials (CBOM)** for every software, hardware and service component. Uses automated scanners, manual surveys and supplier attestations. Output feeds directly into Stage A.

### 7.2.2  **A – Assessment of Quantum Risk**

*Goal* – compute a **Quantum‑Adjusted Risk Score (QARS)** for each asset by blending data shelf‑life, migration effort and CRQC timeline inputs. **High‑risk** items are prioritised first for Stage R slots; **medium‑ and low‑risk** items also enter Stage R roadmapping (later waves and periodic re‑assessment cadence) rather than being excluded from migration planning.

### 7.2.3  **R – Road‑mapping & Readiness Planning**

*Goal* – translate scores into a time‑phased, resourced roadmap aligned to EU milestones (2026 / 2030 / 2035) `[NIS-CG-PQC-ROADMAP]` and Lithuanian milestones (2027‑05‑01 / 2031‑01‑01 / 2036‑01‑01) `[LT-PQC-GUIDELINES]`. Outputs Gantt charts, budget forecasts and supplier alignment plans. Detailed in §10.

### 7.2.4  **E – Execution & Migration**

*Goal* – deploy PQC or hybrid primitives using controlled roll‑outs, rollback strategies and performance monitoring. Produces migration run‑books and incident telemetry.

### 7.2.5  **K – Key‑Governance & Continuous Improvement**

*Goal* – sustain crypto‑agility through continuous scanning, supplier attestations, KPIs and policy refreshes. Feeds new discoveries back to Stage P, closing the loop.


## 7.3  Artefact hand‑offs

| From ▶ To | Artefact                               | Format                | Purpose                          |
| --------- | -------------------------------------- | --------------------- | -------------------------------- |
| P ▶ A     | CBOMs (per system)                     | CycloneDX JSON + sig  | Input for risk scoring           |
| A ▶ R     | QARS risk registry                     | CSV / Grafana feed    | Prioritise backlog               |
| R ▶ E     | Work‑package definitions               | Jira Epics + Stories  | Guide migration teams            |
| E ▶ K     | Deployment telemetry, incident reports | Prometheus / GRC logs | Measure success, trigger alerts  |
| K ▶ P     | Revised asset list, KPIs               | JSON diff, dashboard  | Refresh inventory & repeat cycle |


## 7.4  Governance layers

### 7.4.1  Strategic layer

*PAREK Steering Committee* (quarterly) endorses roadmaps, budget, and policy changes.

### 7.4.2  Operational layer

*Crypto Working Group* (monthly) coordinates cross‑team dependencies, tooling upgrades and incident response.

### 7.4.3  Tactical layer

Dedicated *Migration Squads* execute Jira stories, report blockers and feed metrics to dashboards.


## 7.5  Alignment with PQC Methodology (§6)

Section 6 introduces the **discover → assess → plan → execute → improve** cycle at conceptual level.  This chapter grounds that abstract model in concrete artefacts, roles and data flows, forming the *Rosetta Stone* that maps theory to practice.

Key alignment points:

- **Inventory before surgery** principle manifests as the strict P ▶ A gate.
- **Crypto‑agility first** translates into K metrics (# low‑risk ECDSA certs trending → 0).


## 7.6  Integration with supply‑chain (§13)

Supplier CBOMs are imported into Stage P; supplier roadmaps and compliance clauses sit in Stage R; supplier attestation SLAs are monitored in Stage K.  Thus, the framework treats third‑party components as *co‑equal citizens* in the life‑cycle.


## 7.7  Quality gates & escalation paths

Programme quality gates G1–G4 are defined once here and reused in Stages P, A, R, E and K (see also §8.4, §9.6, §10.8, §11.7).

| Gate | Stage transition | Definition | Owner | If not met |
| ---- | ---------------- | ---------- | ----- | ---------- |
| **G1 — Inventory readiness** | P → A | Programme-level CBOM coverage target **≥ 95 %**. **Exception:** known urgent/high-risk assets (LT high-risk criteria or QARS triage candidates) **may** enter Stage A risk assessment immediately without waiting for global 95 % coverage; remaining coverage is tracked via the gap register / CAPA. | CISO (or Asset-Inventory Lead under CISO) | Inventory CAPA; block bulk Stage A only where exception does not apply |
| **G2 — QARS sign-off** | A → R | CISO signs off the QARS registry / risk heatmap; anomalies re-scored. (Not a pilot go-live gate.) | CISO (+ NKSC liaison for LT essential entities) | Re-score; pause roadmap until sign-off |
| **G3 — Production / migration readiness** | R → E | Budget approval **plus** production-readiness evidence (tests, validated rollback, supplier HSM certificates as applicable). | CISO (security), CIO (availability), CFO (budget) | Escalate to Steering Committee / CFO |
| **G4 — Governance loop closure** | K (loop) | KPI trend green for **3 consecutive months**, **or** programme-closure attestation when closing a wave; Board informed; CISO/CGO operational. | CGO with CISO | Open incident review; extend programme oversight |

Each gate has documented entry and exit criteria in the stage chapters above.


## 7.8  Toolchain reference stack

| Stage | Open‑source baseline tools              | Commercial alternatives             |
| ----- | --------------------------------------- | ----------------------------------- |
| P     | Open-source binary cryptography discovery scanner (e.g. tools from the [Open Quantum Safe](https://openquantumsafe.org/) ecosystem), `cyclonedx-python-lib` | Venafi TLS Protect, Fortanix DSM    |
| A     | `pandas` + `scripts/qars_calc.py`       | RSA Archer, ServiceNow VRM          |
| R     | Open-source roadmap / Gantt planner, GitLab Roadmaps | Atlassian Advanced Roadmaps         |
| E     | `openssl‑oqs`, QEMU testbed             | Entrust nShield, Thales CipherTrust |
| K     | Grafana, Prometheus                     | Splunk ES, Elastic SIEM             |

A Terraform module (`scripts/terraform/parek‑stack.tf`) provisions the open‑source stack for pilots.


## 7.9  Maturity model

| Level                | Characteristics                                  | Typical KPI values          |
| -------------------- | ------------------------------------------------ | --------------------------- |
| **1 – Ad hoc**       | No CBOM, PQC unknown, vendors unmanaged          | SC‑1 < 10 %                 |
| **2 – Defined**      | Static inventory, pilot QARS, roadmap draft      | SC‑1≈50 %, QARS cov. ≥ 30 % |
| **3 – Managed**      | Approved roadmap, hybrid pilots in prod          | SC‑1≥90 %, KPI trend ↑      |
| **4 – Quantitative** | Real‑time metrics, full PQC for high‑risk assets | KPI SLA ≤ 5 % viol.         |
| **5 – Optimising**   | Continuous crypto‑agility, auto‑rotation         | Zero unsupported algs       |

Stage K owns the maturity assessment and reports progression each quarter.


## 7.10  Next steps for readers

- **Practitioners** – walk through [examples/worked-example.md](../examples/worked-example.md) (SME/municipality and enterprise profiles).
- **Architects** – dive into §8–12 for deep‑dive guidance per stage; cross‑reference §16 for reference architectures.
- **Project managers** – reference §10 for detailed timelines (EU 2026/2030/2035 + LT 2027‑05‑01 / 2031‑01‑01 / 2036‑01‑01) and resource models.
- **Suppliers** – jump to §13 for contract clauses, CBOM spec requirements and the *PQC‑ready* procurement principle from `[LT-PQC-GUIDELINES, §3.2.6]`.
- **Auditors and regulators** – §15 (KPIs), §14 (RACI) and §20 (consolidated references) provide the evidence trail.

