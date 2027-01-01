#!/usr/bin/env bash
#-------------------------------------------------------------------------------
# build-pdf.sh — compile PAREK Handbook to PDF or LaTeX
#
# Usage:
#   ./build-pdf.sh                → builds output/parek-handbook.pdf
#   ./build-pdf.sh tex            → builds .tex instead of PDF
#   ./build-pdf.sh draft tex      → builds output/parek-handbook-draft.tex
#
# Compatible with Bash 3.2+ (macOS /bin/bash) and newer.
#-------------------------------------------------------------------------------

set -euo pipefail

# 0. Detect shell
if [[ -n "${ZSH_VERSION:-}" ]]; then echo "[info] Running under ZSH"
elif [[ -n "${BASH_VERSION:-}" ]]; then echo "[info] Running under BASH"
else echo "[warn] Unknown shell"; fi

# 0a. Always run from the repository root (this script lives in scripts/)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${REPO_ROOT}"
echo "[info] Working directory: ${REPO_ROOT}"

# 1. Setup
GREEN="\033[0;32m"; BOLD="\033[1m"; NC="\033[0m"
msg() { echo -e "${GREEN}${BOLD}[pdf]${NC} $1"; }

OUT_DIR="output"
DEFAULT_NAME="parek-handbook"

# Handle args
SUFFIX=""
BUILD_TEX="false"
for arg in "$@"; do
  if [[ "$arg" == "tex" ]]; then BUILD_TEX="true"
  else SUFFIX="${arg}"; fi
done

# Reject path traversal or slash in optional suffix (draft label only)
if [[ -n "$SUFFIX" ]]; then
  if [[ "$SUFFIX" == *".."* || "$SUFFIX" == *"/"* ]]; then
    echo "[error] Invalid suffix (path characters not allowed): $SUFFIX" >&2
    exit 1
  fi
  if [[ ! "$SUFFIX" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]; then
    echo "[error] Invalid suffix (use letters, digits, dot, underscore, hyphen): $SUFFIX" >&2
    exit 1
  fi
fi

if [[ "$BUILD_TEX" == "true" ]]; then
  EXT="tex"
else
  EXT="pdf"
fi
EXT_UPPER=$(echo "$EXT" | tr '[:lower:]' '[:upper:]')
OUT_FILE="${DEFAULT_NAME}${SUFFIX:+-${SUFFIX}}.${EXT}"
TARGET="${OUT_DIR}/${OUT_FILE}"
TMP_LIST="$(mktemp)"
trap 'rm -f "$TMP_LIST"' EXIT

# 2. Tool check
for cmd in pandoc pandoc-crossref; do
  command -v "$cmd" >/dev/null || { echo "[error] Missing: $cmd"; exit 1; }
done

if [[ "$BUILD_TEX" != "true" ]]; then
  command -v xelatex >/dev/null || {
    echo "[error] Missing: xelatex for PDF build"; exit 1
  }
fi

# 3. Gather sources
msg "Generating ordered chapter list…"
{
  find front-matter -type f -name "*.md"
  find part1        -type f -name "*.md"
  find part2        -type f -name "*.md"
  find part3        -type f -name "*.md"
} | sort -V > "$TMP_LIST"

[[ -s "$TMP_LIST" ]] || { echo "[error] No chapters found."; exit 1; }

# Bash 3.2 has no mapfile/readarray
FILES=()
while IFS= read -r chapter || [[ -n "$chapter" ]]; do
  [[ -n "$chapter" ]] && FILES+=("$chapter")
done < "$TMP_LIST"

[[ ${#FILES[@]} -gt 0 ]] || { echo "[error] No chapters found."; exit 1; }

# 4. Output dir
mkdir -p "$OUT_DIR"

# 5. Pandoc includes
HEADER="assets/pandoc/header.tex"
AFTER="assets/pandoc/after-body.tex"
INCLUDE_ARGS=()
[[ -f "$HEADER" ]] && INCLUDE_ARGS+=(--include-in-header="$HEADER")
[[ -f "$AFTER"  ]] && INCLUDE_ARGS+=(--include-after-body="$AFTER")

PDF_ENGINE_ARGS=()
if [[ "$BUILD_TEX" != "true" ]]; then
  PDF_ENGINE_ARGS+=(--pdf-engine=xelatex)
fi

BUILD_DATE="$(date +%Y-%m-%d)"

# 6. Run Pandoc
msg "Building ${EXT_UPPER} → ${TARGET}"

# ${arr[@]+"${arr[@]}"} keeps empty arrays safe under set -u on Bash < 4.4
pandoc \
  --from markdown+yaml_metadata_block+smart \
  ${INCLUDE_ARGS[@]+"${INCLUDE_ARGS[@]}"} \
  ${PDF_ENGINE_ARGS[@]+"${PDF_ENGINE_ARGS[@]}"} \
  --metadata lang=en \
  --metadata title="PAREK Framework - EU Post-Quantum Cryptography Transition Handbook" \
  --metadata author="PAREK Editorial Team" \
  --metadata subject="Post-quantum cryptography transition methodology for EU organisations" \
  --metadata date="${BUILD_DATE}" \
  --variable geometry:a4paper \
  --variable papersize:a4 \
  --toc --toc-depth=2 \
  --filter pandoc-crossref \
  -o "$TARGET" \
  ${FILES[@]+"${FILES[@]}"}

msg "✅ ${EXT_UPPER} successfully generated: $TARGET"
