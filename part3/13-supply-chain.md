---
title: "13 Supply-Chain Integration"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 13 Supply-Chain Integration

> **Purpose of this chapter** – embed post‑quantum cryptography (PQC) requirements into the entire supplier life‑cycle so that every external component, cloud service and piece of hardware entering the organisation's environment supports PAREK objectives and timelines (EU NIS-CG 2026 / 2030 / 2035 + LT 2027‑05‑01 / 2031‑01‑01 / 2036‑01‑01) `[NIS-CG-PQC-ROADMAP, LT-PQC-GUIDELINES]`. The chapter operationalises the *PQC-ready procurement* principle from `[LT-PQC-GUIDELINES, §3.2.6]`.


## 13.1  Why supply‑chain matters in the quantum era 

Modern digital estates are a mosaic of proprietary SaaS APIs, open‑source libraries, OEM devices and managed service providers.  Research by ENISA shows that 75 % of successful crypto‑deprecation projects failed **not** because internal teams resisted change but because third‑party dependencies lagged two to three years behind security roadmaps.  Quantum migration exacerbates this risk: a single RSA‑signed software update from a vendor can re‑introduce vulnerable primitives across thousands of endpoints.  Therefore, PQC adoption is no longer an internal programme but a **supply‑chain transformation endeavour**.  Section 13 defines the contractual hooks, technical artefacts (CBOM/SBOM), validation workflows and governance forums required to make suppliers first‑class citizens in the PAREK lifecycle.

## 13.2  Scope and definitions

**Supplier** means any external legal entity that designs, builds, sells or operates software, hardware or services running in, or interfacing with, the organisation’s production or pre‑production environments.  This includes SaaS providers, IaaS/PaaS cloud vendors, OEM hardware suppliers, open‑source project maintainers (where code is bundled), consultants and contract developers.  **Supply‑chain integration** spans four control layers: *onboarding*, *contracting*, *operation*, and *termination*.  The chapter applies to all suppliers whose deliverables contain or rely on cryptographic functions, regardless of whether those functions are explicitly exposed to the organisation (e.g., TLS) or hidden inside firmware.


## 13.3  Objectives 

1. **Cryptographic transparency** – every supplier must furnish a machine‑readable Cryptography Bill of Materials (CBOM) aligned to CycloneDX **1.6/1.7**.
2. **PQC readiness** – contractual milestones align with §13.5 and LT binding dates: hybrid/test capability by **2027-12-31** (Tier planning); Tier-1 FIPS-validated PQC in production by **2030-06-30**; Tier-2 by **2030-12-31**; LT high-risk alignment **2031-01-01**; **PQC-only** by **2035-12-31** / LT **2036-01-01**.
3. **Continuous assurance** – suppliers attest quarterly that no **standalone** unsupported classical public-key algorithms (RSA≤2048, ECC P‑256, SHA‑1 signatures) appear **outside approved hybrid mechanisms**; classical primitives **inside** organisation-approved hybrid/composite schemes remain permitted during transition (§6.4.5).
4. **Incident response** – suppliers notify the organisation within 24 hours of any crypto‑related CVE with a CVSS score ≥ 7.0.


## 13.4  Supplier segmentation model

The organisation classifies suppliers into **three tiers**:

| Tier                | Criteria                                                        | Examples                                 | Governance cadence                  |
| ------------------- | --------------------------------------------------------------- | ---------------------------------------- | ----------------------------------- |
| **1 – Strategic**   | Provides mission‑critical platforms or handles classified data. | Core banking engine, national ID cloud.  | Quarterly steering; on‑site audits. |
| **2 – Operational** | Supports key business processes but without systemic impact.    | CRM SaaS, managed network.               | Semi‑annual review; remote audit.   |
| **3 – Commodity**   | Easily replaceable, low data sensitivity.                       | Peripheral hardware, bulk email gateway. | Annual self‑assessment.             |

The tier determines the depth of CBOM detail, test evidence, and contract clauses required.  Tier 1 suppliers must present signed CBOMs, PQC migration roadmaps and evidence of internal crypto‑agility testing.  Tier 3 suppliers may supply a simplified attestation if they leverage a certified Tier 1 sub‑provider.


## 13.5  Contractual requirements 

All new or renewed contracts **must** include a *PQC Annex* covering:

1. **CBOM delivery schedule** – initial CBOM within 30 days of contract signature; refreshed artefact with each major release or monthly for SaaS.
2. **PQC migration milestones** – align with the organisation’s roadmap (§10):
   - ML‑KEM / ML‑DSA hybrid capability in test by **2027‑12‑31**.
   - FIPS‑validated PQC primitives in production by **2030‑06‑30** for Tier 1; **2030‑12‑31** for Tier 2 (LT essential entities must meet 2031‑01‑01 in any case `[LT-PQC-GUIDELINES]`).
   - **PQC‑only** delivery (no quantum‑vulnerable public‑key schemes) by **2035‑12‑31**, aligned with NIS-CG milestones and `[NIST-ALG-TRANSITION-2026]` (IR 8547 transition dates are superseded for organisational planning; see §20).
   - *PQC‑ready* clauses per `[LT-PQC-GUIDELINES, §3.2.6]`: configuration‑level algorithm swaps; hybrid mode during transition; supplier commitment to a published PQC roadmap.
3. **Algorithm deprecation clause** – supplier shall not introduce or re‑enable algorithms listed on the organisation’s *Forbidden Algorithm List* (FAL).
4. **Crypto incident SLA** – acknowledge within 2 business hours; provide root‑cause analysis within 5 working days.
5. **Audit & testing rights** – organisation may perform penetration tests focused on cryptographic endpoints once per calendar year, subject to 10 days’ notice.
6. **Termination for non‑compliance** – failure to meet milestone dates may trigger penalty fees up to 5 % of annual contract value or early termination.

> *Tip –* Legal teams should store the PQC Annex as a standalone template (assets/contracts/pqc‑annex.docx) to streamline procurement.  All clauses reference external artefacts (CBOM spec, FAL) by version number to avoid re‑negotiation when the lists update.


## 13.6  Technical artefacts and interfaces

### 13.6.1  Cryptography Bill of Materials (CBOM)

Under the **Cyber Resilience Act** `[EU-CRA]`, manufacturers must furnish a **machine-readable SBOM** for products with digital elements; a **CBOM** (cryptography-focused bill of materials) is a **PAREK best-practice extension**—not mandated by CRA—built on CycloneDX `cryptographic-asset` components with `cryptoProperties` (CycloneDX 1.6/1.7).

A CBOM is a JSON document listing:

- Algorithm (e.g., `rsa2048`, `ml-kem-768`)
- Protocol context (`tls1.3`, `ssh2`) and key sizes
- Certificates or key IDs, including expiry and usage (signing, encryption)
- Hardware anchoring (TPM, HSM model & firmware version)
- Compliance tags (FIPS 203, CC EAL4+)

Suppliers must sign the CBOM using DSSE (in‑toto) and attach the signature envelope as `*.cbom.sig`.

### 13.6.2  SBOM‑CBOM linkage

If a supplier already provides a Software Bill of Materials (SBOM), the CBOM should reference SBOM components via CycloneDX `externalReferences` / BOM-Link (`urn:cdx:...`) for traceability. Full example: `templates/cbom-example.cdx.json`. Example snippet:

```json
{
  "serialNumber": "urn:uuid:3e671687-395b-41f5-a30f-a58921a69b79",
  "components": [
    {
      "type": "cryptographic-asset",
      "name": "TLS 1.3",
      "bom-ref": "crypto:tls:1.3",
      "cryptoProperties": {
        "assetType": "protocol",
        "protocolProperties": {
          "type": "tls",
          "version": "1.3",
          "cipherSuites": [
            {
              "name": "TLS_AES_256_GCM_SHA384",
              "algorithms": [
                "crypto:x25519:tls1.3",
                "crypto:ml-kem-768:tls1.3",
                "crypto:x25519mlkem768:hybrid-ke"
              ],
              "identifiers": ["0x1302"]
            }
          ],
          "cryptoRefArray": [
            "crypto:x25519mlkem768:hybrid-ke"
          ]
        }
      }
    }
  ],
  "externalReferences": [
    {
      "type": "bom",
      "url": "urn:cdx:7b8e9f0a-1b2c-3d4e-5f60-7a8b9c0d1e2f/1"
    }
  ]
}
```

### 13.6.3  Delivery channels

- **API** – Tier 1 suppliers push CBOMs to `/api/v1/cbom` with OAuth 2.0 MTLS.
- **S3 bucket** – Tier 2 post JSON files to `s3://cbom‑uploads/<supplier>/<YYYY‑MM>/`.
- **Email gateway** – Tier 3 may email CBOMs signed with PGP; files routed to an ingest Lambda.

### 13.6.4  Validation pipeline

Upon receipt, the organisation’s **Crypto Intake Service** performs:

1. **Schema validation** – rejects non‑conformant JSON.
2. **Signature check** – DSSE verification against supplier’s root cert.
3. **Policy scan** – flag forbidden algorithms; raise ticket if found.
4. **Graph merge** – append assets to central CBOM graph database.

**Security controls (mandatory):**

- **File-size limits** and streaming parse to mitigate DoS on the ingest path.
- **Tenant isolation** per supplier (separate buckets, DB schemas, or namespaces).
- **Confidentiality** — encryption at rest for sensitive cryptographic inventories; least-privilege access.
- **Retention policy** — align with contract and GDPR; define deletion after programme closure.

Failures trigger alerts to the *Supplier Risk Queue* (Jira project `SRQ`).


## 13.7  Supplier assessment workflow

The following swim‑lane illustrates the annual assessment for a Tier 1 supplier:

```
Supplier ─┬─► Submit self-assessment (questionnaire Q-PQC-001)
          │
Risk Team ├─► Score questionnaire (scale 0-5)
          │
Crypto-Sec COE ├─► Review CBOM → run lab tests (hybrid TLS)
              │
Procurement ─┴─► Evaluate penalties/bonuses → update contract
```

Scores below 3 trigger a **Corrective Action Plan (CAP)**.  CAP tasks are tracked in the PAREK Programme backlog and must close within 90 days.  Suppliers with sustained scores ≥4 across two consecutive assessments may earn incentive rebates (1 % of contract value) or preferred tender status.


## 13.8  Tooling ecosystem

| Function            | Recommended tool / spec | Notes                   |
| ------------------- | ----------------------- | ----------------------- |
| CBOM authoring      | `cyclonedx‑python‑lib`  | CLI + library support   |
| DSSE signing        | `sigstore/cosign`       | Leverage Fulcio CA      |
| Validation pipeline | Custom Go microservice  | Pluggable policy engine |
| Graph storage       | Neo4j or Amazon Neptune | Supports GraphQL API    |
| Dashboard & KPIs    | Grafana + Prometheus    | CBOM ingestion metrics  |

Integration playbooks live under `scripts/integration/` with Terraform modules for AWS and Azure, ensuring suppliers can spin up the same pipeline in their staging environments.


## 13.9  Governance forums

- **Quarterly Supplier Cryptography Board (SCB)** – chaired by the CISO; Tier 1 suppliers present migration progress.  Outputs: meeting minutes, updated risk register.
- **Monthly CBOM Ops Call** – operational teams review ingestion metrics, false‑positive rates, upcoming schema changes.
- **Annual PQC Summit** – all suppliers invited; roadmap updates, lessons learned, and tooling demos shared.  Attendance is a contract requirement for Tier 1 and 2 suppliers.

Governance artefacts are stored in SharePoint folder `Governance/Supply‑Chain/` and referenced in Document Control.


## 13.10  Integration with PAREK KPIs

The following metrics flow into §15:

| KPI ID   | Metric                           | Target           | Data source        |
| -------- | -------------------------------- | ---------------- | ------------------ |
| **SC‑1** | Suppliers with on-time CBOM and attestation (§15 catalogue) | ≥ 95 %           | CBOM intake logs   |
| **SC‑2** | Mean CBOM ingestion latency      | ≤ 2 h            | Pipeline dashboard |
| **SC‑3** | % Tier 1 PQC‑capable in test     | 100 % by 2027‑Q4 | Supplier roadmap   |
| **SC‑4** | Crypto incident SLA breach count | 0 per quarter    | GRC ticket system  |

These KPIs feed the executive dashboard and are reported to regulators under NIS‑2 critical‑infrastructure obligations.


## 13.11  Common pitfalls & mitigations

1. **Volume overwhelm** – thousands of CBOM files per month; mitigate with batched digests and delta ingestion.
2. **Schema drift** – suppliers using outdated CycloneDX versions; mandate schema URI pinning and auto‑reject mismatches.
3. **Shadow suppliers** – fourth‑party components hidden inside Tier 2 deliverables; enforce SBOM‑CBOM linkage and random audits.
4. **Legal bottlenecks** – protracted clause negotiations; maintain pre‑approved PQC Annex template and fallback MSA language.
5. **False sense of security** – signed CBOM ≠ secure crypto; supplement with periodic binary scans and penetration tests.


## 13.12  Future outlook

The **Cyber Resilience Act (Regulation (EU) 2024/2847)** `[EU-CRA]` requires machine-readable **SBOM** disclosure and vulnerability reporting (reporting active **2026-09-11**; main obligations **2027-12-11**). **CBOM** remains a PAREK voluntary artefact aligned to CycloneDX **1.6/1.7**, where `cryptographic-asset` is a first-class component type with `cryptoProperties` `[CycloneDX-1.6]` `[CycloneDX-1.7]`. Suppliers should adopt current CycloneDX schemas to support richer lifecycle metadata (retirement, key-rotation schedules). Quantum-safe HSM certifications (FIPS 140-3 with PQC profiles) are commercially available. When the organisation's *Approved Crypto Module List* (ACM) refreshes, **contracts do not self-amend**: Procurement and Legal run a **formal change-control** process (contract addendum / negotiated clause update, supplier notification, re-attestation window) before new ACM requirements bind suppliers. Binding Lithuanian PQC deadlines are set in **Government Resolution No. 185** `[LT-GOV-RES-185]` (2026-03-25), with NKSC reminders `[LT-NKSC-PQC-2026-12]`; suppliers serving LT essential cybersecurity subjects must align with **2027-05-01**, **2031-01-01** and **2036-01-01** milestones in `[LT-PQC-GUIDELINES]`.


## 13.13  References

This chapter cites: `[CycloneDX-1.6]`, `[CycloneDX-1.7]`, `[ENISA-PQC-2025]`, `[EU-CRA]`, `[EU-NIS2]`, `[LT-GOV-RES-185]`, `[LT-NKSC-PQC-2026-12]`, `[NIS-CG-PQC-ROADMAP]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-CSWP-39]`, `[NIST-SP-1800-38B]`, `[NIST-SP-1800-38C]`, `[LT-CSL]`, `[LT-PQC-GUIDELINES]`, `[LT-CRYPTO-INVENTORY-GAIRES]`, `[LT-CRYPTO-INVENTORY-FORM]`, `[TNO-PQC-HANDBOOK-2]`. Sigstore Cosign 2.x is the reference attestation toolchain. Full bibliographic entries live in §20.
