#!/usr/bin/env bash
#-------------------------------------------------------------------------------
# scripts/setup.sh — bootstrap Pandoc tool-chain and filters for PAREK
#
# Usage:
#   chmod +x ./scripts/setup.sh && ./scripts/setup.sh
#
# Python: no pip packages are required for the handbook PDF toolchain. QARS
# tests use the stdlib only (python3 -m unittest). On PEP 668 systems, pip is
# not invoked; use a venv only if you add optional third-party dependencies.
#
# Linux installs pinned official Pandoc 3.1.8 + pandoc-crossref v0.3.17.0
# (SHA-256 verified). Distro Pandoc packages are a different ABI
# (Ubuntu 24.04 ships 3.1.3; Ubuntu 26.04 ships 3.7).
#-------------------------------------------------------------------------------
set -euo pipefail

GREEN="\033[0;32m"
NC="\033[0m"
BOLD="\033[1m"

msg() {
  echo -e "${GREEN}${BOLD}[setup]${NC} $1"
}

# Official Pandoc 3.1.8 + pandoc-crossref v0.3.17.0 (built against Pandoc 3.1.8)
PANDOC_VERSION="3.1.8"
PANDOC_CROSSREF_VERSION="v0.3.17.0"
PANDOC_CROSSREF_SHA256="15a49a07ac99696d58cf36fe717810d71172311b6f0ddff63a991b4402f3ebcd"

TMP_DIR=""
cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT INT TERM

verify_sha256() {
  local file="$1"
  local expected="$2"
  local actual
  if command -v sha256sum >/dev/null 2>&1; then
    actual="$(sha256sum "$file" | awk '{print $1}')"
  else
    actual="$(shasum -a 256 "$file" | awk '{print $1}')"
  fi
  if [[ "$actual" != "$expected" ]]; then
    echo "[error] SHA-256 mismatch for $(basename "$file") (expected ${expected}, got ${actual})" >&2
    exit 1
  fi
}

#------------------------------------------------
# 1. Detect package manager
#------------------------------------------------
if command -v apt-get >/dev/null 2>&1; then
  PM="apt"
elif command -v dnf >/dev/null 2>&1; then
  PM="dnf"
elif command -v brew >/dev/null 2>&1; then
  PM="brew"
elif command -v pacman >/dev/null 2>&1; then
  PM="pacman"
else
  echo "Unsupported package manager. Please install tools manually." >&2
  exit 1
fi

msg "Using package manager: $PM"

#------------------------------------------------
# 2. Install LaTeX tools (and Homebrew Pandoc on macOS)
#------------------------------------------------
case "$PM" in
  apt)
    sudo apt-get update
    sudo apt-get install -y texlive texlive-latex-extra wget unzip curl ca-certificates xz-utils
    ;;
  dnf)
    sudo dnf install -y texlive-scheme-medium wget unzip curl xz
    ;;
  brew)
    brew update
    brew install pandoc
    brew install --cask mactex-no-gui
    ;;
  pacman)
    sudo pacman -Sy --needed texlive-most wget unzip curl xz
    ;;
esac

#------------------------------------------------
# 3. Install pinned Pandoc + pandoc-crossref on Linux
#------------------------------------------------
msg "Installing Pandoc ${PANDOC_VERSION} and pandoc-crossref ${PANDOC_CROSSREF_VERSION}"

if [[ "$OSTYPE" == "darwin"* ]]; then
  if brew list pandoc-crossref &>/dev/null; then
    msg "pandoc-crossref already installed via Homebrew"
  else
    brew install pandoc-crossref
  fi

elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
  ARCH="$(uname -m)"
  case "$ARCH" in
    x86_64|amd64)
      PANDOC_ASSET="pandoc-${PANDOC_VERSION}-linux-amd64.tar.gz"
      PANDOC_SHA256="c07923a65321b4246658635edce517ae6578abb65396bff914feef37bc48784b"
      ;;
    aarch64|arm64)
      echo "[error] pandoc-crossref ${PANDOC_CROSSREF_VERSION} publishes an x86-64 Linux binary only." >&2
      echo "[error] Use an amd64/x86_64 host, or install a matching Pandoc ${PANDOC_VERSION} pair manually." >&2
      exit 1
      ;;
    *)
      echo "[error] Unsupported Linux architecture: ${ARCH}" >&2
      exit 1
      ;;
  esac

  TMP_DIR="$(mktemp -d)"
  PANDOC_URL="https://github.com/jgm/pandoc/releases/download/${PANDOC_VERSION}/${PANDOC_ASSET}"
  CROSSREF_ASSET="pandoc-crossref-Linux.tar.xz"
  CROSSREF_URL="https://github.com/lierdakil/pandoc-crossref/releases/download/${PANDOC_CROSSREF_VERSION}/${CROSSREF_ASSET}"

  msg "Downloading ${PANDOC_URL}"
  curl --fail --location --silent --show-error \
    --output "${TMP_DIR}/${PANDOC_ASSET}" \
    "$PANDOC_URL"
  verify_sha256 "${TMP_DIR}/${PANDOC_ASSET}" "$PANDOC_SHA256"
  tar -xzf "${TMP_DIR}/${PANDOC_ASSET}" -C "$TMP_DIR"
  PANDOC_BIN="${TMP_DIR}/pandoc-${PANDOC_VERSION}/bin/pandoc"
  if [[ ! -f "$PANDOC_BIN" ]]; then
    echo "[error] pandoc binary not found in archive" >&2
    exit 1
  fi
  sudo install -m 0755 "$PANDOC_BIN" /usr/local/bin/pandoc

  msg "Downloading ${CROSSREF_URL}"
  curl --fail --location --silent --show-error \
    --output "${TMP_DIR}/${CROSSREF_ASSET}" \
    "$CROSSREF_URL"
  verify_sha256 "${TMP_DIR}/${CROSSREF_ASSET}" "$PANDOC_CROSSREF_SHA256"
  tar -xJf "${TMP_DIR}/${CROSSREF_ASSET}" -C "$TMP_DIR"
  CROSSREF_BIN="${TMP_DIR}/pandoc-crossref"
  if [[ ! -f "$CROSSREF_BIN" ]]; then
    echo "[error] pandoc-crossref binary not found in archive" >&2
    exit 1
  fi
  sudo install -m 0755 "$CROSSREF_BIN" /usr/local/bin/pandoc-crossref

else
  echo "[error] Unsupported OS for Pandoc / pandoc-crossref install" >&2
  exit 1
fi

#------------------------------------------------
# 4. Verify
#------------------------------------------------
msg "Verifying installations"
PANDOC_FOUND="$(pandoc --version | awk 'NR==1 { print; exit }')"
CROSSREF_FOUND="$(pandoc-crossref --version | awk 'NR==1 { print; exit }')"
echo "$PANDOC_FOUND"
echo "$CROSSREF_FOUND"
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
  if [[ "$PANDOC_FOUND" != "pandoc ${PANDOC_VERSION}"* ]]; then
    echo "[error] Expected pandoc ${PANDOC_VERSION} on PATH, found: ${PANDOC_FOUND}" >&2
    echo "[error] Distro pandoc (if installed) must not shadow /usr/local/bin/pandoc." >&2
    exit 1
  fi
  if [[ "$CROSSREF_FOUND" != *"v0.3.17"* && "$CROSSREF_FOUND" != *"0.3.17"* ]]; then
    echo "[error] Expected pandoc-crossref ${PANDOC_CROSSREF_VERSION}, found: ${CROSSREF_FOUND}" >&2
    exit 1
  fi
fi

msg "All dependencies installed successfully (Pandoc PDF toolchain)."
msg "Optional: run QARS unit tests with: python3 -m unittest discover -s tests -v"
msg "Optional: run repo checks with: python3 scripts/check_repo.py"
