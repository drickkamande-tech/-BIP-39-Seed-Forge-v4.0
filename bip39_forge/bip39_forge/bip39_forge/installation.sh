#!/usr/bin/env bash
# ============================================================
# BIP-39 Seed Forge — One-line Installer (Linux / macOS)
# ============================================================
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/drickkamande-tech/bip39-seed-forge/main/installation.sh | bash
# Or locally:
#   bash installation.sh
# ============================================================

set -e

REPO="https://github.com/drickkamande-tech/bip39-seed-forge.git"
DIR="${HOME}/.local/share/bip39-seed-forge"

GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BOLD='\033[1m'
NC='\033[0m'

echo -e "${CYAN}${BOLD}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}${BOLD}║                                                              ║${NC}"
echo -e "${CYAN}${BOLD}║        🔐  BIP-39 SEED FORGE — INSTALLER                     ║${NC}"
echo -e "${CYAN}${BOLD}║            v4.0.0 • Zero Dependencies • Python 3.8+          ║${NC}"
echo -e "${CYAN}${BOLD}║                                                              ║${NC}"
echo -e "${CYAN}${BOLD}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

# ── Check Python ──
if ! command -v python3 >/dev/null 2>&1; then
    echo -e "${RED}[!] python3 not found. Please install Python 3.8+ first.${NC}"
    echo "    Linux:   sudo apt install python3 python3-pip"
    echo "    macOS:   brew install python3"
    exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info[0]}.{sys.version_info[1]}")')
PY_MAJOR=$(python3 -c 'import sys; print(sys.version_info[0])')
PY_MINOR=$(python3 -c 'import sys; print(sys.version_info[1])')

if [ "${PY_MAJOR}" -lt 3 ] || [ "${PY_MAJOR}" -eq 3 -a "${PY_MINOR}" -lt 8 ]; then
    echo -e "${RED}[!] Python 3.8+ required. Found: ${PY_VERSION}${NC}"
    exit 1
fi
echo -e "${GREEN}[✓]${NC} Python ${PY_VERSION} detected"

# ── Check pip ──
if ! python3 -m pip --version >/dev/null 2>&1; then
    echo -e "${YELLOW}[*]${NC} pip not found — trying to install it..."
    if command -v apt >/dev/null 2>&1; then
        sudo apt install -y python3-pip
    elif command -v brew >/dev/null 2>&1; then
        brew install pip
    else
        echo -e "${RED}[!] Could not install pip automatically.${NC}"
        echo "    Install pip manually and re-run."
        exit 1
    fi
fi
echo -e "${GREEN}[✓]${NC} pip available"

# ── Check git ──
if ! command -v git >/dev/null 2>&1; then
    echo -e "${RED}[!] git not found. Please install git first.${NC}"
    exit 1
fi
echo -e "${GREEN}[✓]${NC} git available"

echo ""

# ── Clone or update ──
if [ -d "${DIR}" ]; then
    echo -e "${YELLOW}[*]${NC} Existing installation found. Updating..."
    if (cd "${DIR}" && git pull --quiet); then
        echo -e "${GREEN}[✓]${NC} Updated"
    else
        echo -e "${YELLOW}[*]${NC} Update failed — re-cloning..."
        rm -rf "${DIR}"
        git clone --quiet "${REPO}" "${DIR}"
        echo -e "${GREEN}[✓]${NC} Cloned"
    fi
else
    echo -e "${YELLOW}[*]${NC} Cloning repository..."
    mkdir -p "$(dirname "${DIR}")"
    git clone --quiet "${REPO}" "${DIR}"
    echo -e "${GREEN}[✓]${NC} Cloned to ${DIR}"
fi

echo ""

# ── Install ──
echo -e "${YELLOW}[*]${NC} Installing package..."
cd "${DIR}"
python3 -m pip install --quiet -e .

# ── Verify ──
if command -v bip39-forge >/dev/null 2>&1; then
    VERSION=$(bip39-forge --version 2>/dev/null || echo "unknown")
    echo -e "${GREEN}[✓]${NC} ${VERSION} installed successfully"
    echo ""
    echo -e "${CYAN}══════════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}${BOLD}  🎉 INSTALLATION COMPLETE!${NC}"
    echo -e "${CYAN}══════════════════════════════════════════════════════════════${NC}"
    echo ""
    echo -e "  ${BOLD}Try it now:${NC}"
    echo ""
    echo -e "    ${YELLOW}bip39-forge start${NC}                    ${GREEN}# 12-word phrase${NC}"
    echo -e "    ${YELLOW}bip39-forge start --words 24${NC}         ${GREEN}# 24-word phrase${NC}"
    echo -e "    ${YELLOW}bip39-forge start --words 12 --count 5${NC}"
    echo ""
    echo -e "  ${BOLD}Documentation:${NC}"
    echo ""
    echo -e "    ${CYAN}https://github.com/drickkamande-tech/bip39-seed-forge${NC}"
    echo ""
    echo -e "  ${BOLD}Warning:${NC} Educational use only. ${RED}Do NOT use for real funds.${NC}"
    echo ""
else
    echo -e "${RED}[!] Installation completed but 'bip39-forge' command not found.${NC}"
    echo "    Try running: python3 -m bip39_forge start"
    echo "    Or check that your Python user-bin directory is on PATH:"
    echo "      export PATH=\"\$HOME/.local/bin:\$PATH\""
    exit 1
fi
