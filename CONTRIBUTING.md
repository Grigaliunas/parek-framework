# Contributing to the PAREK Framework

Thank you for helping improve the *PAREK Framework: EU Post-Quantum Cryptography Transition Handbook*. This repository holds the Markdown source, templates, examples, and tooling for the handbook. Contributions that clarify methodology, fix errata, improve scripts, or extend templates are welcome.

Please also read:

- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — community standards
- [SECURITY.md](SECURITY.md) — vulnerability and sensitive errata reporting

## How to propose changes

1. **Fork** the repository (or use a branch with write access).
2. **Create a topic branch** from the default branch, for example:
   ```bash
   git checkout -b section-08-typos
   ```
3. **Edit** only the files that belong to your change (chapter Markdown, templates, scripts, tests, or docs).
4. **Validate** locally using the commands below.
5. **Open a Pull Request** against the default branch. Reference any related issue number. Use the PR checklist so reviewers can verify hygiene checks and citation rules.

Small, focused PRs (one chapter, one script, or one template) are easier to review than large mixed changes.

## Local checks (required before opening a PR)

Run these from the repository root:

```bash
# Unit tests
python3 -m unittest discover -s tests -v

# Repository hygiene (links, encoding, templates)
python3 scripts/check_repo.py

# Shell script lint
shellcheck scripts/*.sh
```

If you change CBOM or other JSON/CSV templates under `templates/`, validate those artefacts as well (schema / sample load) before pushing.

### HTML handbook build

To regenerate the HTML handbook:

```bash
python3 scripts/build_html.py
```

Do not commit generated output unless a maintainer asks you to.

## Terminology and citation conventions

- Prefer glossary terms from [part3/17-glossary.md](part3/17-glossary.md) (CEN/CENELEC / ISO-aligned wording where available).
- Use current NIST names in new text (**ML-KEM**, **ML-DSA**, **SLH-DSA**; **FN-DSA** for FIPS 206 work-in-progress). Former project names (Kyber, Dilithium, SPHINCS+, FALCON) appear only as historical aliases.
- In-text citations use bracketed identifiers of the form `[ID]` (for example `[NIST-FIPS-203]` or `[EU-NIS2, EU-CRA]`).
- Every `[ID]` must resolve to an entry in [part3/20-references.md](part3/20-references.md). If you introduce a new source, add it there first and keep the ID stable.
- Prefer ASCII hyphens (`-`) in paths and code samples. Do **not** introduce U+2011 (non-breaking hyphen) in code fences or scripts; `scripts/check_repo.py` rejects them.

See §20.7 in `part3/20-references.md` for the handbook’s citation conventions.

## Tone and style

Match the existing handbook voice:

- Practitioner-oriented, precise, and regulator-aware (EU / Lithuanian context where relevant).
- Prefer measurable artefacts (CBOM, QARS, RACI, KPIs) over marketing language.
- Keep chapter purpose callouts, tables, and cross-references consistent with neighbouring sections.
- When editing Lithuanian material under `docs/lt/`, do **not** use semicolons (`;`) in prose — follow the Lithuanian editorial convention used in that tree.

## What belongs in issues vs. PRs

- **Bug / errata / tooling defects** → use the Bug report issue form.
- **Methodology, QARS, CBOM, or governance proposals** → use the Methodology proposal issue form, then a PR once direction is agreed.
- **Unfixed security vulnerabilities** → do **not** open a public issue; follow [SECURITY.md](SECURITY.md).

## License

By contributing, you agree that your contributions are licensed under the same [MIT License](LICENSE) that covers this repository.
