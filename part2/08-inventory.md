---
title: "8 P – Post-Quantum Asset & Algorithm Inventory"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 8 P – Post-Quantum Asset & Algorithm Inventory

> **Purpose** — describe how to catalogue all cryptographic assets and algorithms so that subsequent risk scoring (Stage A) is based on complete, reliable data. The chapter aligns with `[NIST-SP-1800-38C]`, `[CycloneDX-1.6]`, and the Lithuanian KAM cryptography-inventory guidelines `[LT-CRYPTO-INVENTORY-GAIRES, LT-CRYPTO-INVENTORY-FORM]`.

## 8.1 What is a CBOM?

A **Cryptography Bill of Materials (CBOM)** is a machine-readable inventory (CycloneDX 1.6 JSON with `component:type="cryptography"`) listing every algorithm, key, certificate, protocol and crypto-module used by a software, hardware or service component. Think of it as an SBOM for cryptography. Lithuanian essential cybersecurity subjects must additionally produce the inventory in the format required by `[LT-CRYPTO-INVENTORY-FORM]` and refresh it **at least every three years** `[LT-CRYPTO-INVENTORY-GAIRES]`.

## 8.2 Minimal discovery workflow

| Step | Action                         | Tool / Source           | Output |
| ---- | ------------------------------ | ----------------------- | ------ |
| 1    | Binary & source code scan      | `oqs-scanner`, regex, vendor SBOMs, `NIST-SP-1800-38C` discovery patterns | Algorithm list |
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

Fields 7–9 mirror the Lithuanian `[LT-CRYPTO-INVENTORY-GAIRES]` taxonomy and are mandatory for entities subject to NKSC oversight.

## 8.4 Quality gate G1 (inventory lock)

- **Metric** — % assets with valid CBOM ≥ 95 %.
- **Owner** — Asset-Inventory Lead.
- **Tool** — Grafana dashboard `CBOM-coverage`.
- **LT compliance** — for essential cybersecurity subjects, the inventory must be locked **before 2027-05-01** and re-locked at least every 36 months thereafter.

If coverage < 95 %, raise a Corrective Action Plan and block Stage A.

## 8.5 Outputs

- **CBOM repository** — `git@repo:cbom/` with one JSON per system.
- **Gap register** — CSV of unscanned or unknown assets.
- **Coverage dashboard** — auto-refreshed via Prometheus.
- **Lithuanian-format inventory** — `assets/templates/inventory/lt-pqc-inventory.xlsx` mapped from CBOM JSON.

## 8.6 Common pitfalls

1. **Duplicate asset IDs** — enforce UUID naming.
2. **Missing hardware mapping** — integrate CMDB export.
3. **Supplier lag** — tie CBOM submission to invoice milestones.
4. **Schema drift** — pin the exact CycloneDX 1.6 schema URI; reject mismatches at ingest.
5. **Hidden third-party crypto** — bundled libraries inside SaaS; require SBOM-CBOM cross-reference (§13).

## 8.7 Next steps

Once G1 is passed, hand off the consolidated CBOM set to Stage A for QARS calculation. Retain automated nightly scans to catch drift, and schedule the next mandatory full inventory refresh under `[LT-CRYPTO-INVENTORY-GAIRES]`.
