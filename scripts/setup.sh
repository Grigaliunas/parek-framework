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
# Linux installs a pinned official Pandoc + matching pandoc-crossref pair
# (SHA-256 verified). Distro Pandoc packages are often a different ABI.
#-------------------------------------------------------------------------------
set -euo pipefail

GREEN="\033[0;32m"
NC="\033[0m"
BOLD="\033[1m"

msg() {
  echo -e "${GREEN}${BOLD}[setup]${NC} $1"
}

# Official Pandoc 3.8.2 + pandoc-crossref 0.3.22 (built against Pandoc 3.8.2)
PANDOC_VERSION="3.8.2"
PANDOC_CROSSREF_VERSION="v0.3.22"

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
      PANDOC_SHA256="3252c5fd8234925f46973f4f17f852ccda64777a0c631d5735861c7eb4d69132"
      CROSSREF_ASSET="pandoc-crossref-Linux-X64.tar.xz"
      CROSSREF_SHA256="401b8aa8dcdfe1ea5a3939353bdab2a76bc4198d3ccc3cadec1c9181f8f65377"
      ;;
    aarch64|arm64)
      PANDOC_ASSET="pandoc-${PANDOC_VERSION}-linux-arm64.tar.gz"
      PANDOC_SHA256="898b5c1f6bcab8a60253cca1027e43476efa22d1ce99232bb958cd11803bcb90"
      CROSSREF_ASSET="pandoc-crossref-Linux-ARM64.tar.xz"
      CROSSREF_SHA256="af2bc788dd60fd0bf25ea5e61e7f0e92825ef9ee5b868cfc1c72395f9216ab17"
      ;;
    *)
      echo "[error] Unsupported Linux architecture: ${ARCH}" >&2
      exit 1
      ;;
  esac

  TMP_DIR="$(mktemp -d)"
  PANDOC_URL="https://github.com/jgm/pandoc/releases/download/${PANDOC_VERSION}/${PANDOC_ASSET}"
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
  verify_sha256 "${TMP_DIR}/${CROSSREF_ASSET}" "$CROSSREF_SHA256"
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
pandoc --version | head -n 1
pandoc-crossref --version | head -n 1

msg "All dependencies installed successfully (Pandoc PDF toolchain)."
msg "Optional: run QARS unit tests with: python3 -m unittest discover -s tests -v"
msg "Optional: run repo checks with: python3 scripts/check_repo.py"
