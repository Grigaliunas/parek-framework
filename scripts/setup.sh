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
#-------------------------------------------------------------------------------
set -euo pipefail

GREEN="\033[0;32m"
NC="\033[0m"
BOLD="\033[1m"

msg() {
  echo -e "${GREEN}${BOLD}[setup]${NC} $1"
}

# Pinned pandoc-crossref Linux release (tar.xz contains single binary pandoc-crossref)
PANDOC_CROSSREF_VERSION="v0.3.17.0"
PANDOC_CROSSREF_URL="https://github.com/lierdakil/pandoc-crossref/releases/download/${PANDOC_CROSSREF_VERSION}/pandoc-crossref-Linux.tar.xz"
PANDOC_CROSSREF_SHA256="15a49a07ac99696d58cf36fe717810d71172311b6f0ddff63a991b4402f3ebcd"

TMP_DIR=""
cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT INT TERM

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
# 2. Install Pandoc & LaTeX tools
#------------------------------------------------
case "$PM" in
  apt)
    sudo apt-get update
    sudo apt-get install -y pandoc texlive texlive-latex-extra wget unzip curl ca-certificates
    ;;
  dnf)
    sudo dnf install -y pandoc texlive-scheme-medium wget unzip curl
    ;;
  brew)
    brew update
    brew install pandoc
    brew install --cask mactex-no-gui
    ;;
  pacman)
    sudo pacman -Sy --needed pandoc texlive-most wget unzip curl
    ;;
esac

#------------------------------------------------
# 3. Install pandoc-crossref (platform-specific)
#------------------------------------------------
msg "Installing pandoc-crossref ${PANDOC_CROSSREF_VERSION}"

if [[ "$OSTYPE" == "darwin"* ]]; then
  if brew list pandoc-crossref &>/dev/null; then
    msg "pandoc-crossref already installed via Homebrew"
  else
    brew install pandoc-crossref
  fi

elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
  TMP_DIR="$(mktemp -d)"
  ARCHIVE="${TMP_DIR}/pandoc-crossref-Linux.tar.xz"
  msg "Downloading ${PANDOC_CROSSREF_URL}"
  curl --fail --location --silent --show-error \
    --output "$ARCHIVE" \
    "$PANDOC_CROSSREF_URL"

  ACTUAL_SHA="$(sha256sum "$ARCHIVE" | awk '{print $1}')"
  if [[ "$ACTUAL_SHA" != "$PANDOC_CROSSREF_SHA256" ]]; then
    echo "[error] SHA-256 mismatch for pandoc-crossref (expected ${PANDOC_CROSSREF_SHA256}, got ${ACTUAL_SHA})" >&2
    exit 1
  fi

  tar -xJf "$ARCHIVE" -C "$TMP_DIR"
  BIN="${TMP_DIR}/pandoc-crossref"
  if [[ ! -f "$BIN" ]]; then
    echo "[error] pandoc-crossref binary not found in archive" >&2
    exit 1
  fi
  chmod +x "$BIN"
  sudo install -m 0755 "$BIN" /usr/local/bin/pandoc-crossref

else
  echo "[error] Unsupported OS for pandoc-crossref install" >&2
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