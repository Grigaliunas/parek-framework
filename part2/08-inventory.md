---
title: "8 P – Post-Quantum Asset & Algorithm Inventory"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 8 P – Post-Quantum Asset & Algorithm Inventory

> **Purpose** — describe how to catalogue all cryptographic assets and algorithms so that subsequent risk scoring (Stage A) is based on complete, reliable data. The chapter aligns with `[NIST-SP-1800-38C]`, CycloneDX **1.6 and 1.7** `[CycloneDX-1.6]`, and the Lithuanian KAM cryptography-inventory guidelines `[LT-CRYPTO-INVENTORY-GAIRES, LT-CRYPTO-INVENTORY-FORM]`, with binding inventory deadlines for essential/important entities under Government Resolution No. 185 `[LT-GOV-RES-185]`.

## 8.1 What is a CBOM?

A **Cryptography Bill of Materials (CBOM)** is a machine-readable inventory (CycloneDX **1.6 or 1.7** JSON with components of `type: cryptographic-asset` and populated **`cryptoProperties`** — not the legacy `component:type="cryptography"` extension) listing every algorithm, key, certificate, protocol and crypto-module used by a software, hardware or service component. Think of it as an SBOM for cryptography. See `templates/cbom-example.cdx.json` for a conformant minimal example.

Lithuanian essential and important cybersecurity subjects must additionally produce the inventory in the format required by `[LT-CRYPTO-INVENTORY-FORM]`, refresh it **at least every three years** `[LT-CRYPTO-INVENTORY-GAIRES]`, and meet the inventory lock deadline in `[LT-GOV-RES-185]` (aligned with the **2027-05-01** milestone in `[LT-PQC-GUIDELINES]`).

## 8.2 Minimal discovery workflow

| Step | Action                         | Tool / Source           | Output |
| ---- | ------------------------------ | ----------------------- | ------ |
| 1    | Binary & source code scan      | Open-source cryptography discovery scanner (e.g. OQS ecosystem tools), regex, vendor SBOMs, `NIST-SP-1800-38C` discovery patterns | Algorithm list |
| 2    | Network traffic sampling       | Zeek, Wireshark, Suricata | Cipher-suite map |
| 3    | Certificate inventory          | CT logs, PKI DB         | x509 dump |
| 4    | Supplier CBOM ingest           | API / S3 / email (§13)  | External JSON |
| 5    | Manual survey for edge assets  | Form / spreadsheet      | Gap register |
| 6    | Map to LT inventory taxonomy   | `[LT-CRYPTO-INVENTORY-FORM]` | LT-compliant inventory |

Run steps 1–4 in parallel; perform step 5 only if coverage < 95 %; step 6 is mandatory for entities under NKSC supervision.

## 8.3 Essential data fields

1. `algorithm` — e.g., `rsa-2048`, `ecdh-p256`, `ml-kem-768`, `ml-dsa-65`, `slh-dsa-sha2-128s`.
2. `context` — `tls1.3`, `ssh2`, `jwt`, `cms`, `cose`, `tpm`, `pkcs11`.
3. `keySize` / `parameterSet`.
4. `usage` — signing, encryption, key agreement, MAC, hash.
5. `expires` — ISO date for certificates/keys.
6. `hardwareAnchor` — HSM/TPM model + firmware (FIPS 140-3 cert ID where available).
7. `purpose` — data-in-transit, data-at-rest, signing, authentication, integrity.
8. `infrastructure` — internal network, public/private/hybrid cloud, mobile/web app, remote work, integrated/IoT device, API.
9. `responsibility` — direct in-house management vs. third-party provider/vendor.
10. `scanTimestamp` and a digital signature (`*.cbom.sig`).

Fields 7–9 mirror the Lithuanian `[LT-CRYPTO-INVENTORY-GAIRES]` taxonomy and are mandatory for entities subject to NKSC oversight. Tabular exports may start from `templates/inventory-template.csv` before CBOM normalisation.

## 8.4 Quality gate G1 — Inventory readiness (Stage P → A)

Canonical definition: §7.7. Summary for Stage P:

- **Metric** — % in-scope assets with valid CBOM ≥ **95 %** (catalogue target **P-1** ≥ 98 % in steady state, §15).
- **Owner** — **CISO** (or Asset-Inventory Lead under CISO).
- **Tool** — Grafana dashboard `CBOM-coverage`.
- **Exception** — assets meeting **LT high-risk criteria** or flagged as **QARS triage candidates** may proceed to Stage A before programme-wide 95 % coverage; track residual gaps in the gap register and CAPA until P-1 targets are met.
- **LT compliance** — for essential and important cybersecurity subjects, the inventory must be locked **before 2027-05-01** per `[LT-GOV-RES-185]` and `[LT-PQC-GUIDELINES]`, then re-locked at least every 36 months thereafter `[LT-CRYPTO-INVENTORY-GAIRES]`.

If coverage < 95 % **and** no G1 exception applies, raise a Corrective Action Plan and defer bulk Stage A entry.

## 8.5 Outputs

- **CBOM repository** — `git@repo:cbom/` with one JSON per system (schema **1.6 or 1.7**).
- **Gap register** — CSV of unscanned or unknown assets.
- **Coverage dashboard** — auto-refreshed via Prometheus.
- **Starter templates** — `templates/inventory-template.csv` (spreadsheet / LT mapping) and `templates/cbom-example.cdx.json` (`cryptographic-asset` + `cryptoProperties`).
- **Lithuanian-format inventory** — national form mapped from CBOM JSON per `[LT-CRYPTO-INVENTORY-FORM]`.

## 8.6 Common pitfalls

1. **Duplicate asset IDs** — enforce UUID naming.
2. **Missing hardware mapping** — integrate CMDB export.
3. **Supplier lag** — tie CBOM submission to invoice milestones.
4. **Schema drift** — pin the supported CycloneDX **1.6 and/or 1.7** schema URIs; accept both when the ingest pipeline implements them; reject **unsupported** spec versions (do not treat 1.7 as invalid solely because 1.6 is the reference baseline).
5. **Legacy CBOM shapes** — migrate off non-standard `type="cryptography"` blobs to official `cryptographic-asset` entries.
6. **Hidden third-party crypto** — bundled libraries inside SaaS; require SBOM–CBOM cross-reference (§13).

## 8.7 Tiered CBOM scanning cadence

Use one tiered model everywhere inventory drift is monitored (§6.4.6, §9.4, §12.5):

| Tier | Scope (examples) | Delta / drift check | Notes |
| ---- | ---------------- | ------------------- | ----- |
| **Critical / Tier-1 & internet-facing** | Public APIs, payment edges, national ID interfaces | **Hourly** CBOM delta / policy drift | Feeds K-1 alerting |
| **High / essential systems** | Core business platforms, regulated workloads | **Nightly** refresh | Aligns with QARS ETL in §9.4 |
| **Standard estate** | Remaining in-scope assets | **Weekly** full delta scan | Default for bulk CMDB |
| **Full inventory re-lock** | Entire programme scope | **≤ 36 months** (LT) and after major estate changes | Mandatory LT/NKSC cycle |

## 8.8 Next steps

Once G1 is satisfied (including approved exceptions), hand off the consolidated CBOM set to Stage A for QARS calculation. Apply the tiered cadence in §8.7, and schedule the next mandatory full inventory re-lock under `[LT-CRYPTO-INVENTORY-GAIRES]` and `[LT-GOV-RES-185]`.