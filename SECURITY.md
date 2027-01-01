# Security and Errata Reporting Policy

The PAREK Framework handbook and its tooling are maintained as an open practitioner resource. We take reports of security-relevant defects and material technical errata seriously.

## Reporting channel (encrypted)

Please send **encrypted** reports to the project maintainer using OpenPGP.

- **Public key:** [https://keys.openpgp.org/vks/v1/by-fingerprint/C50563680363AC9BA62A988914EFFC0894F42364](https://keys.openpgp.org/vks/v1/by-fingerprint/C50563680363AC9BA62A988914EFFC0894F42364)
- **Fingerprint:** `C505 6368 0363 AC9B A62A 9889 14EF FC08 94F4 2364`

Encrypt the report to that key before sending. Do not paste private exploit details, credentials, or unfixed vulnerability descriptions into public GitHub issues, pull requests, or discussions.

## Scope

In scope for this policy:

| Area | Examples |
| ---- | -------- |
| **Handbook content errata** | Incorrect cryptographic guidance, unsafe defaults, misleading migration advice, citation or timeline errors that could cause harmful implementation choices |
| **Tooling / scripts** | Defects in `scripts/` (QARS calculator, repo checks, build helpers, shell wrappers) that could produce wrong risk scores, corrupt artefacts, or unsafe automation |
| **Templates** | CBOM / inventory / control-evidence templates that encode unsafe assumptions or leak sensitive patterns when filled with real data |

Out of scope (use ordinary issues or PRs instead): typos that do not change meaning, purely editorial wording, feature requests, and methodology proposals that are not security-sensitive.

## Preferred process

1. Confirm the finding against the latest default branch.
2. Encrypt a concise report (affected path or chapter, impact, reproduction steps, suggested fix if known) to the OpenPGP key above.
3. Allow a reasonable window for acknowledgement and remediation before any public disclosure.
4. After a fix lands (or the maintainer confirms the issue is not exploitable / not security-sensitive), a public issue or PR may document the errata for transparency.

We will acknowledge encrypted reports when practicable, assess impact against handbook guidance and tooling behaviour, and prioritise fixes that could lead organisations to weaken cryptography or mis-score quantum risk.

## What not to open as public issues

**Do not** open public GitHub issues, PRs, or discussions for:

- Unfixed vulnerabilities in scripts, templates, or published guidance
- Proof-of-concept exploit details, weaponised payloads, or step-by-step abuse instructions
- Secrets, private keys, personal data, or organisation-specific inventory dumps discovered while testing

Non-sensitive handbook corrections and tooling bugs that cannot reasonably be abused may use the public Bug report form once any security-sensitive aspect has been cleared through this policy.
