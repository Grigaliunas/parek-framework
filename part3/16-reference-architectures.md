---
title: "16 Reference Architectures & Tooling"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 16  Reference Architectures & Tooling

> **Purpose of this chapter** – provide opinionated, EU‑aligned reference architectures that engineering teams can adopt or adapt when implementing PAREK migrations.  Each pattern embraces open‑source baselines, indicates where commercial substitutes may slot in, and highlights regulatory hooks (NIS 2, DORA, CRA, eIDAS 2).


## 16.1  Reading guide

Each subsection presents:

1. **Context** – why the pattern matters.
2. **Diagram** – ASCII or UML sketch.
3. **Component list** – open‑source baseline + commercial alternatives.
4. **EU compliance notes** – which articles/standards the pattern satisfies.
5. **Implementation tips** – common pitfalls, performance notes.

Full Terraform or Helm charts live in `assets/infra/`.


## 16.2  PQ‑ready PKI (*Pattern RA‑PKI‑EU*)

### 16.2.1  Context

Most TLS, code‑signing and device‑auth chains depend on a X.509 hierarchy.  Upgrading to hybrid or PQ‑only certificates without forklift replacements requires a crypto‑agile PKI.

### 16.2.2  Diagram

```
               EU Trust List (EUTL)
                      │
        ┌─────────────┴─────────────┐
        │        OFFLINE ROOT       │  (RSA-4096 + ML-DSA-87)
        └──────┬──────────┬─────────┘
               │          │
        ┌──────┴───┐  ┌───┴────┐
        │  ISSUING │  │ ISSUING│   (ML-DSA-65 + RSA-4096; FN-DSA at root once FIPS 206 finalises)
        │   CA-A   │  │  CA-B  │
        └──┬───┬───┘  └───┬───┬─┘
           │   │         │   │
       ┌───┴─┐ └─┐   ┌───┴─┐ └─┐
       │ TLS │  IoT  │Code │  VPN  (leafs: hybrid certs)
```

### 16.2.3  Components

| Function | Open‑source             | Commercial                       |
| -------- | ----------------------- | -------------------------------- |
| CA core  | EJBCA CE                | Entrust PKIaaS EU                |
| HSM      | SoftHSM + PKCS#11       | Thales Luna HSM7 (EU datacentre) |
| ACME     | `certbot` (OQS‑patched) | Sectigo Certificate Manager      |

### 16.2.4  EU compliance

- **eIDAS 2** QES requirements → Offline root must be hosted in EU + QTSP audit.
- **NIS 2 Art. 21** technical controls → dual control on root key ceremonies.

### 16.2.5  Implementation tips

- Use **nested / composite signatures**: e.g. RSA‑4096 outer, ML-DSA-87 inner to satisfy legacy clients.
- **Verification rules (fail closed):** document which verifier must succeed for trust — typically verify the **inner PQ signature** and the **outer classical** signature when policy mandates hybrid; if policy requires the PQ inner and it is **missing or invalid**, treat the certificate or artefact as **untrusted** (do not fall back to classical-only unless explicitly allowed by CP-01).
- Test OCSP responders for 4 kB cert sizes.


## 16.3  Hybrid TLS termination (*RA‑TLS‑HYB*)

### Context

Web/API gateways must negotiate hybrid **ML-KEM + X25519** (e.g. **X25519MLKEM768** per `[IETF-RFC-10024]`) yet preserve performance.

### Diagram

```
Users ──► CDN / edge TLS 1.3 terminator ─► Envoy Edge ─► Service Mesh ─► App Pods
            │ X25519MLKEM768            │ X25519MLKEM768      │ mTLS (OQS-gRPC)
```

### Components

| Layer | OSS baseline               | Commercial EU‑hosted         |
| ----- | -------------------------- | ---------------------------- |
| CDN / edge TLS | Envoy Gateway, HAProxy 3.x PQC builds, CDN with TLS 1.3 + hybrid groups | Akamai Secure Edge PQC, Cloudflare PQC edge (TLS termination) |
| Proxy | Envoy 1.31 + OQS‑BoringSSL | NGINX Plus FIPS‑PQC module   |
| mTLS  | OQS‑gRPC                   | Istio with Thales DataShield |

### EU notes

- CRA requires “state‑of‑the‑art” crypto; main manufacturer obligations apply from **2027-12-11** `[EU-CRA]`. Hybrid TLS using IETF-registered groups (`X25519MLKEM768`, `SecP256r1MLKEM768`, `SecP384r1MLKEM1024`) `[IETF-RFC-10024]` supports defensible transition before PQC-only cutovers.
- GDPR Art. 32 encryption → document cipher suite in RoPA.

### Tips

- Enable **GREASE** support to avoid middlebox drops.
- Capture baseline latency; expect +2‑5 ms at 1 kB handshake growth.


## 16.4  Secure code‑signing pipeline (*RA‑CODE‑SIGN*)

### Diagram

```
Git Commit ─► CI Build ─► Cosign Sign (ML-DSA-65) ─► Rekor Transparency Log ─► Artifactory
```

### Components

| Step   | Tool (OSS)                            | Alt (Commercial)        |
| ------ | ------------------------------------- | ----------------------- |
| Sign   | `sigstore/cosign` (ML-DSA-65 key)     | Venafi CodeSign Protect |
| Log    | `sigstore/rekor` EU cluster           | Ledger EU Notary        |
| Verify | `cosign verify` (ML-DSA-65 pubkey)    | Jenkins PQC plugin      |

### EU alignment

- CRA mandates SBOM/CVEs disclosure → attach CBOM + SBOM via Sigstore DSSE.
- DORA ICT ‑ data integrity → use Transparency Log proofs.


## 16.5  CBOM ingestion & graph (*RA‑CBOM‑EU*)

### Diagram

```
Supplier CBOM JSON ─► API Gateway (OAuth) ─► Kafka topic `cbom.raw`
        │                                   │
        └───────── error queue ─────────────┘
                   │
             ETL (Rust Lambda) ─► Neo4j GraphDB ─► Grafana Dash
```

### Components

| Function | OSS             | Commercial          |
| -------- | --------------- | ------------------- |
| Gateway  | Kong Gateway    | Azure APIM EU       |
| Queue    | Kafka           | AWS MSK (eu‑west‑1) |
| Graph    | Neo4j Community | Amazon Neptune      |

### EU notes

- Store all supplier data within EEA to satisfy GDPR Art. 44.


## 16.6  Crypto‑agile secret management (*RA‑SECRETS*)

### Diagram

```
Apps ► HashiCorp Vault (Transit Engine PQC plugin) ► HSM partition (ML-KEM)
```

### Implementation tips

- Use **Key Versioning** to rotate to future algorithms (e.g., ML‑KEM‑1024).
- Enable **Key Type Tags** aligned with `[NIST-ALG-TRANSITION-2026]`: plan disallowance of quantum-vulnerable public-key schemes after **2032-12-31**; restrict ECC below 384-bit sooner per organisational policy.


## 16.6.1  PQC↔QKD bridge (*RA-PQC-QKD-BRIDGE*)

### Context

Quantum key distribution (QKD) is geographically constrained by photon-loss budgets. Toshiba's 2026 PQC bridging design `[TOSHIBA-PQC-BRIDGE-2026]` interlinks geographically separated QKD networks via post-quantum tunnels, achieving global quantum-safe reach without trusted-node chains. The pattern is relevant only to organisations already deploying QKD (research, defence, finance high-assurance back-haul); it complements rather than replaces PQC.

### Diagram

```
   QKD island A ─► KMS-A ─►  PQC tunnel (ML-KEM + ML-DSA mTLS) ◄─ KMS-B ◄─ QKD island B
```

### Components

| Layer | Open-source baseline | Commercial |
|-------|----------------------|------------|
| QKD nodes | ETSI QKD-014 reference stacks | Toshiba KDS, ID Quantique Cerberis XGR |
| KMS bridge | OpenSSL 3.5 LTS + libpqcrypto `[OPENSSL-3.5]` | Toshiba PQC bridging solution `[TOSHIBA-PQC-BRIDGE-2026]` |
| Trust-store | EUTL + custom QKD CA | Vendor-managed PKI |

### EU notes

- Aligns with `[ENISA-PQC-2025]` recommendation that QKD is *complementary* to PQC; the bridge ensures crypto-agility while QKD optical reach scales.
- Useful in Lithuania for cross-border defence/financial back-haul once national QKD pilots scale.


## 16.7  Mapping architectures to PAREK stages

| Stage | Primary reference pattern    | Artefacts produced |
| ----- | ---------------------------- | ------------------ |
| **P** | RA‑CBOM‑EU                   | CBOM graph export  |
| **A** | (N/A) – consumes CBOM        | Risk registry      |
| **R** | Integration of RA‑PKI‑EU     | Roadmap epics      |
| **E** | RA‑TLS‑HYB, RA‑CODE‑SIGN     | Run‑books, metrics |
| **K** | RA‑SECRETS, monitoring stack | KPI dashboards     |


## 16.8  EU compliance cross‑reference (summary)

| Pattern      | NIS 2 | DORA | CRA | eIDAS 2 | GDPR |
| ------------ | ----- | ---- | --- | ------- | ---- |
| RA‑PKI‑EU    | ✔     | —    | —   | ✔       | —    |
| RA‑TLS‑HYB   | ✔     | ✔    | ✔   | —       | ✔    |
| RA‑CODE‑SIGN | ✔     | ✔    | ✔   | ✔       | —    |
| RA‑CBOM‑EU   | ✔     | ✔    | ✔   | —       | ✔    |
| RA‑SECRETS   | ✔     | ✔    | —   | —       | ✔    |

Full mapping sheet lives in `assets/compliance/patterns‑eu‑matrix.xlsx`.


## 16.9  Next steps

As of **1 January 2027**, programme catch-up actions:

- Pilot **RA‑TLS‑HYB** on staging APIs within **8–12 weeks** (hybrid groups per `[IETF-RFC-10024]`).
- Complete code‑signing pipeline migration to **ML-DSA-65** within **one quarter** if not already done.
- Integrate CBOM graph with risk dashboard (Stage K KPI P‑1) before the next NIS 2 audit cycle.


## 16.10  References

This chapter cites: `[EU-CRA]`, `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-FIPS-206-DRAFT]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-CSWP-39]`, `[ETSI-TS-119-996]`, `[ETSI-TR-104-016]`, `[OPENSSL-3.5]`, `[IETF-RFC-10024]`, `[IETF-DRAFT-HYBRID-TLS]`, `[CycloneDX-1.6]`, `[ENISA-PQC-2025]`, `[TOSHIBA-PQC-BRIDGE-2026]`. Full entries in §20.
