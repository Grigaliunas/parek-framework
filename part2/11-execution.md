---
title: "11 E – Execution & Migration"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 11 E – Execution & Migration

> **Purpose of this chapter** — provide a practical playbook for migrating systems from quantum-vulnerable cryptography to post-quantum or hybrid primitives while maintaining service continuity, performance and compliance. It covers deployment models, testing strategies, rollback procedures and quality gates.

## 11.1 Guiding principles

1. **Hybrid first.** Pair PQC primitives with existing X25519/ECDHE/ECDSA until ecosystem maturity allows full cut-over `[NIST-ALG-TRANSITION-2026, IETF-RFC-10024]`.
2. **Incremental roll-out.** Deploy to a small blast radius, monitor, then expand.
3. **Telemetry-driven.** Measure handshake success, latency and error rates in real time.
4. **Reversible.** Every deployment must include an automated rollback path.
5. **Compliance-aligned.** FIPS-approved parameter sets; algorithm policy enforced via crypto providers; LT entities use only standardised algorithms (`[LT-PQC-GUIDELINES, §2.1]`).

## 11.2 Migration patterns

| Pattern ID | Use case | Description | Pros | Cons |
| ---------- | -------- | ----------- | ---- | ---- |
| **M-H-TLS** | Web/API TLS traffic | TLS 1.3 hybrid keyshare **X25519MLKEM768** per **RFC 10024**, default in OpenSSL 3.5 LTS `[OPENSSL-3.5, IETF-RFC-10024]`. | Sub-millisecond cryptographic overhead `[OLUSHOLA-2026, KHAN-2025]`; default in major browsers and CDNs. | Larger ClientHello (~2–3 kB); some middleboxes drop it without GREASE. |
| **M-H-SSH** | Admin shell access | OpenSSH ≥ 9.9 with hybrid `mlkem768x25519-sha256` and ML-DSA host keys. | Easy CI integration; widely available in 2025+ distributions. | Older clients require update. |
| **M-PKI-Hybrid** | Code signing & X.509 | Hybrid certificates per IETF LAMPS or nested signatures (RSA + ML-DSA, ECDSA + ML-DSA) `[KARATSIOLIS-2025]`. | Backwards compatible. | Roughly 2× cert size; verifier complexity. |
| **M-Hash-FW** | IoT firmware updates | SLH-DSA detached signature; verify in bootloader. Stateful LMS/XMSS where counter-management is feasible `[NIST-SP-800-208]`. | Stateless option avoids state sync; audit-friendly. | SLH-DSA signatures ~7–30 kB depending on parameter set. |
| **M-Sym-Wrap** | Long-life data archives | AES-256-GCM (or AEAD) for data; derive/wrap the content key with **HKDF** (or approved KDF) from ML-KEM shared secret, then **AES-KW** or AEAD key wrapping — do **not** encrypt payload bytes directly with ML-KEM. HQC tracked as KEM contingency. | Separates data-at-rest from PQC cadence; aligns with hybrid archive patterns in §6.4.5. | Key-management overhead. |
| **M-PQC-QKD-Bridge** | Inter-region QKD network connectivity | PQC tunnel between geographically separated QKD networks (Toshiba 2026 design pattern) `[TOSHIBA-PQC-BRIDGE-2026]`. | Extends QKD reach without trusted-node chains. | Requires PQC + QKD KMS integration; relevant only for orgs already deploying QKD. |

## 11.3 Deployment workflow

1. **Readiness checkpoint** — ensure Stage R work-package passes the go/no-go gate.
2. **Pre-prod lab** — replicate production traffic with synthetic load; collect baseline metrics.
3. **Canary release** — enable PQC for 1 % of traffic or a single AZ/node.
4. **Observation window** — monitor KPIs (handshake success ≥ 99.9 %, latency ≤ +5 ms).
5. **Gradual ramp-up** — double traffic every 24 h if KPIs green.
6. **Full rollout** — 100 % production traffic.
7. **Post-deployment audit** — verify cert chains, scan for deprecated algorithms.

Automated scripts (`scripts/deploy/hybrid_tls.sh`) orchestrate feature flags via Envoy or nginx annotations.

## 11.4 Testing strategy

| Test type           | Tool / framework           | Success criterion                                    |
| ------------------- | -------------------------- | ---------------------------------------------------- |
| Unit tests          | Google Test / Catch2       | PQC library returns expected ciphertext / signature length. |
| Integration tests   | Docker Compose stack       | Service handshake completes in < 100 ms. |
| Fuzz testing        | libFuzzer + AFL++          | No crashes after 24 h fuzzing. |
| Interop tests       | OpenSSL 3.5 ↔ BoringSSL ↔ rustls | 100 % pass across selected groups. |
| Performance bench   | wrk2, k6, vegeta           | Throughput impact ≤ 5 % of baseline. |
| Side-channel review | TVLA / leakage assessment  | No detectable leakage at the masking order specified `[TOSUN-2025]`. |
| Chaos drills        | Pumba / TC-netem           | Rollback trigger within 30 s of error spike. |

Continuous Integration pipelines run these stages; results export to the standard observability stack.

## 11.5 Rollback & contingency

Every deployment artefact includes:

- **Feature flag** to disable PQC handshake at runtime — allowed only with **formal risk acceptance**, an **explicit time limit**, and **downgrade-monitoring alerts** (SOC rules on classical-only cipher regression).
- **Blue/green** or **canary** deployment environment.
- **Backup certificates/keys** staged and tested.
- **Automated playbook** `scripts/rollback/hybrid_tls_revert.sh`.

Triggers:

- Error rate > 0.5 % sustained for 5 min.
- Latency increase > 50 ms for 5 min.
- Security incident flagged by SOC.
- Detection of a real cryptographic break in the deployed PQC primitive (escalate to CRB; contingency is to fall back to a different family — e.g., HQC or SLH-DSA).

## 11.6 Telemetry & metrics

| Metric ID | Description                          | Target    | Collector  |
| --------- | ------------------------------------ | --------- | ---------- |
| **E-1**   | PQC handshake success rate           | ≥ 99.9 %  | Envoy stats |
| **E-2**   | Median handshake latency (ms)        | ≤ +5 ms   | Prometheus  |
| **E-3**   | Error 5xx ratio during rollout       | ≤ 0.1 %   | Loki logs   |
| **E-4**   | Deprecated cipher usage (per hour)   | 0         | Zeek        |
| **E-5**   | % connections using hybrid PQC group | rising → 100 % by LT 2031-01-01 | Envoy / NGINX |

Dashboards live at `Grafana › PAREK › Execution`.

## 11.7 Quality gate G3 — Production / migration readiness (Stage R → E)

Canonical definition: §7.7. CISO (security), CIO (availability) and CFO (budget) sign off when:

1. All tests pass, KPIs within thresholds.
2. Backout plan validated in staging.
3. Supplier HSM firmware certs present (FIPS 140-3 PQC-capable).
4. Compliance evidence (FIPS cert numbers, EU eIDAS QTSP attestation if applicable) attached to release ticket.
5. For Lithuanian high-risk systems — NKSC notification prepared.

## 11.8 Documentation deliverables

- **Migration run-book** — step-by-step with screenshots/log snippets.
- **Risk acceptance record** — signed PDF by risk owner.
- **Change record** — ITIL ticket with links to pipeline run IDs.
- **Post-implementation review** — lessons learned, metric screenshots.

Stored in `Confluence › PQC › Execution` with version tags matching Git tags.

## 11.9 Common pitfalls & mitigations

1. **TLS library mismatch** — standardise on **OpenSSL 3.5+ LTS** (or equivalent supported PQC provider); run interop tests against BoringSSL and rustls.
2. **Certificate-size blow-up** — enable TLS 1.3 ClientHello size handling; test middleboxes; use FN-DSA for compact root/intermediate signatures once FIPS 206 finalises `[NIST-FIPS-206-DRAFT]`.
3. **Log parser breakage** — update regex patterns to parse new cipher suite names (`X25519MLKEM768`, `MLDSA65`, `SLHDSA-SHA2-128S`).
4. **HSM queue overflow** — capacity-test PQC firmware before prod (ML-DSA verification is fast, signing slower than ECDSA on most HSMs in 2025-2026).
5. **Shadow RSA glue code** — static-link scanners in CI.
6. **Missing crypto-agility** — implement OID/parameter swaps via configuration only `[NIST-CSWP-39, LT-PQC-GUIDELINES, §2.4]`.

## 11.10 Future roadmap (rolling)

- **Full PQ-only mode** in customer-facing services once major browsers ship ML-KEM in stable channels (achieved in 2025–2026 for major Chromium and Firefox derivatives).
- **Algorithm-agility APIs** to hot-swap parameter sets and OIDs.
- **FN-DSA pilots** in root-CA signing once FIPS 206 is final (target H1 2027) `[NIST-FIPS-206-DRAFT]`.
- **HQC pilots** as a code-based KEM contingency once draft FIPS appears.
- **Quantum-safe email and S/MIME** via LAMPS PQC profiles.
- **Stateful LMS/XMSS** where firmware bootloaders cannot accommodate SLH-DSA signature sizes `[NIST-SP-800-208]`.

## 11.11 References

This chapter cites: `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-FIPS-206-DRAFT]`, `[NIST-ALG-TRANSITION-2026]`, `[NIST-CSWP-39]`, `[NIST-SP-800-208]`, `[NIST-SP-1800-38B]`, `[OPENSSL-3.5]`, `[IETF-DRAFT-HYBRID-TLS]`, `[IETF-DRAFT-MLKEM-TLS]`, `[OLUSHOLA-2026]`, `[KHAN-2025]`, `[KARATSIOLIS-2025]`, `[TOSUN-2025]`, `[TOSHIBA-PQC-BRIDGE-2026]`, `[LT-PQC-GUIDELINES]`. Full entries in §20.
