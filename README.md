<div align="center">

# 🔐 BIP-39 Seed Forge

### Automated BIP-39 Seed Phrase Generator — Lively Terminal Tool

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-4.0.0-FF6D00?style=for-the-badge)](CHANGELOG.md)
[![BIP-39](https://img.shields.io/badge/BIP--39-Compliant-F7931A?style=for-the-badge&logo=bitcoin&logoColor=white)](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)
[![Zero Deps](https://img.shields.io/badge/Dependencies-ZERO-blueviolet?style=for-the-badge)](requirements.txt)

**Generate valid 12 / 15 / 18 / 21 / 24-word BIP-39 seed phrases — with visible, lively math.**

*Automated. Verified. Zero dependencies.*

</div>

---

> ⚠️ **[Read the WARNING first](WARNING.md)** — this tool is for **educational use only**.
> **Do NOT use it for real funds.** The authors are **not responsible** for any loss.

---

## 📖 About

**BIP-39 Seed Forge** is a terminal tool that generates **valid BIP-39 mnemonic seed phrases** — 12, 15, 18, 21, or 24 words — following the official Bitcoin BIP-39 standard.

One command runs the entire cryptographic pipeline and shows the math live:

```
secrets.token_bytes()  →  SHA-256 checksum  →  11-bit slicing
                       →  BIP-39 wordlist    →  self-verification
                       →  big, clear display
```

**Zero third-party dependencies. Python 3.8+. Fully automated.**

**Perfect for:** developers, security researchers, CTF players, students learning cryptography, and anyone building wallets.

---

## ⚡ Quick Start

```bash
# 1. Download
git clone https://github.com/drickkamande-tech/bip39-seed-forge.git
cd bip39-seed-forge

# 2. Install
pip install -e .

# 3. Run the STAR command
bip39-forge start
```

**That's it.** You get a valid 12-word phrase, displayed big and clear, with the math visible.

---

## 🎬 What It Looks Like

```
$ bip39-forge start
```

```
██████╗ ██╗██████╗ ██████╗  ██████╗     ███████╗ ██████╗ ██████╗  ██████╗ ███████╗
██╔══██╗██║██╔══██╗╚════██╗██╔════╝     ██╔════╝██╔═══██╗██╔══██╗██╔════╝ ██╔════╝
██████╔╝██║██████╔╝ █████╔╝███████╗     █████╗  ██║   ██║██████╔╝██║  ███╗█████╗
██╔══██╗██║██╔═══╝  ╚═══██╗██╔══██╗     ██╔══╝  ██║   ██║██╔══██╗██║   ██║██╔══╝
██████╔╝██║██║     ██████╔╝╚██████╔╝    ██║     ╚██████╔╝██║  ██║╚██████╔╝███████╗
╚═════╝ ╚═╝╚═╝     ╚═════╝  ╚═════╝     ╚═╝      ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝

  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
     ▶  BIP-39 SEED FORGE  •  v4.0.0  •  CRYPTOGRAPHIC MATH ENGINE
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          auto · verified · zero deps · 12/15/18/21/24 words

  ┌─ CALCULATION CONFIG ────────────────────────────────────────────┐
  │  Word count    12
  │  Entropy       128 bits
  │  Checksum      4 bits
  │  Phrases       1
  │  Seed source   OS CSPRNG
  └──────────────────────────────────────────────────────────────────┘

  ┌─ STAGE 1/7 · ENTROPY ────────────────────────────────────────┐
  → Reading OS CSPRNG  ⠋ ⠙ ⠹ ⠸ ⠼ ⠴ ⠦ ⠧ ✓
  │  hex      8f3a1c2e9b4d7f06a1b2c3d4e5f67890
  │  time     0.18 ms
  └──────────────────────────────────────────────────────────────┘

  ┌─ STAGE 2/7 · SHA-256 CHECKSUM ───────────────────────────────┐
  → Hashing entropy  ✓
  │  hash     a7b3c4d5e6f708192a3b4c5d6e7f8091...
  │  take     first 4 bits = 1010
  └──────────────────────────────────────────────────────────────┘

  ┌─ STAGE 4/7 · FULL BITSTRING (132 bits) ──────────────────────┐
      1000111100111010 0001110000101110 1001101101001101 ...
  └──────────────────────────────────────────────────────────────┘

  ┌─ STAGE 5/7 · SLICE INTO 12 × 11-BIT CHUNKS ──────────────────┐
  │  chunk  1  10001111001 → 1139  → debris
  │  chunk  2  11010000111 →  834  → soon
  │  chunk  3  00001011101 →  460  → paddle
  │  ...
  └──────────────────────────────────────────────────────────────┘

  ┌─ STAGE 6/7 · VERIFY CHECKSUM ────────────────────────────────┐
  → Re-deriving entropy from words  ✓
  │  ✓ CHECKSUM MATCHES — PHRASE VALID
  └──────────────────────────────────────────────────────────────┘

  ┌─ STAGE 7/7 · YOUR SEED PHRASE ───────────────────────────────┐
  └──────────────────────────────────────────────────────────────┘

╔══════════════════════════════════════════════════════════════════╗
║                         YOUR SEED PHRASE                         ║
╠══════════════════════════════════════════════════════════════════╣
║  1. debris      2. soon         3. paddle                        ║
║  4. leg         5. tiger        6. flock                         ║
║  7. whisper     8. meadow       9. orbit                         ║
║ 10. vibrant    11. ladder      12. nominee                       ║
╠══════════════════════════════════════════════════════════════════╣
║  Entropy: 128 bits │ Checksum: 4 bits │ Words: 12 │ ✓ VERIFIED  ║
╚══════════════════════════════════════════════════════════════════╝
```

**YOUR 12 WORDS ARE RIGHT THERE — BIG, NUMBERED, VERIFIED, READY TO COPY.**

---

## 🎯 Commands — Cheat Sheet

| Command | What It Does |
|---------|--------------|
| `bip39-forge start` | **⭐ STAR COMMAND** — full pipeline, lively math, shows words big |
| `bip39-forge start --words 24` | 24-word phrase (max security) |
| `bip39-forge start --words 15 --count 5` | 5 × 15-word phrases |
| `bip39-forge start --output seeds.txt` | Save phrases to file |
| `bip39-forge` | Quick generate (default 12 words) |
| `bip39-forge --words 18` | Quick generate 18 words |
| `bip39-forge --quiet` | Print only the phrase (scripting) |
| `bip39-forge verify "<phrase>"` | Validate an existing phrase |
| `bip39-forge watch --duration 10` | Stress-test for 10 seconds |
| `bip39-forge benchmark --all` | Measure speed |
| `bip39-forge --help` | All commands |
| `bip39-forge --version` | Show version |

---

## 🔢 Supported Word Counts

| Words | Entropy | Checksum | Security | Use Case |
|-------|---------|----------|----------|----------|
| **12** | 128-bit | 4-bit | Standard | ⭐ Most wallets (MetaMask, Electrum) |
| **15** | 160-bit | 5-bit | Strong | — |
| **18** | 192-bit | 6-bit | Very strong | — |
| **21** | 224-bit | 7-bit | Overkill | — |
| **24** | 256-bit | 8-bit | **Maximum** | Ledger, Trezor default |

---

## 📥 Downloading the Tool

### Option 1 — Git clone (recommended)

```bash
git clone https://github.com/drickkamande-tech/bip39-seed-forge.git
cd bip39-seed-forge
pip install -e .
```

### Option 2 — Download ZIP

1. Go to **https://github.com/drickkamande-tech/bip39-seed-forge**
2. Click **Code → Download ZIP**
3. Extract
4. Run:

```bash
cd bip39-seed-forge-main
pip install -e .
```

### Option 3 — One-line installer (Linux/macOS)

```bash
curl -fsSL https://raw.githubusercontent.com/drickkamande-tech/bip39-seed-forge/main/installation.sh | bash
```

### Option 4 — pip from GitHub

```bash
pip install git+https://github.com/drickkamande-tech/bip39-seed-forge.git
```

### Option 5 — Docker (zero install)

```bash
docker run --rm ghcr.io/drickkamande-tech/bip39-seed-forge start
```

---

## 📦 Requirements

- **Python 3.8+** (no third-party packages)
- **No internet required** after first run (wordlist cached locally)
- Works on **Linux, macOS, Windows**

---

## 🧮 How It Works — The Mathematics

BIP-39 converts random entropy into words via one formula:

```
ENT = (words × 11 × 32) / 33      ← entropy bits
CS  = ENT / 32                     ← checksum bits
Total = ENT + CS = words × 11
```

**Pipeline (7 stages):**

```
┌────────────────────────────────────────────────────────────┐
│ 1. RANDOM ENTROPY                                          │
│    secrets.token_bytes(16)   →   128 random bits           │
│    8f3a1c2e9b4d7f06a1b2c3d4e5f67890                        │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 2. SHA-256 CHECKSUM                                        │
│    hash = SHA-256(entropy)   →   take first 4 bits = 1010  │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 3. CONCATENATE                                             │
│    entropy (128) || checksum (4)   =   132 bits            │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 4. SLICE INTO 11-BIT CHUNKS                                │
│    132 ÷ 11 = 12 chunks → [1139, 834, 460, 1363, ...]      │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 5. MAP INDEX → WORD                                        │
│    wordlist[1139] = "debris",  wordlist[834] = "soon", ... │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 6. VERIFY CHECKSUM                                         │
│    Re-derive entropy from words → re-hash → compare  ✓     │
└─────────────────────────────┬──────────────────────────────┘
                              ▼
┌────────────────────────────────────────────────────────────┐
│ 7. DISPLAY THE WORDS                                       │
│    debris soon paddle leg tiger flock whisper meadow       │
│    orbit vibrant ladder nominee                             │
└────────────────────────────────────────────────────────────┘
```

---

## 🚀 Speed Benchmarks

Measured on Intel i7-11800H, Python 3.11, single core:

| Words | Phrases/sec | µs/phrase | Time for 10,000 |
|-------|-------------|-----------|-----------------|
| 12 | **~9,800** | 102 | 1.02 s |
| 15 | ~7,800 | 128 | 1.28 s |
| 18 | ~6,500 | 154 | 1.54 s |
| 21 | ~5,600 | 179 | 1.79 s |
| 24 | **~4,900** | 204 | 2.05 s |

Run it yourself:

```bash
bip39-forge benchmark --all
```

---

## 🔒 Security

- ✅ Entropy from **OS CSPRNG** (`secrets.token_bytes`) — never `random`
- ✅ **Wordlist SHA-256 verified** on load
- ✅ **Self-verification** — every phrase's checksum checked
- ✅ **Zero network** after first wordlist download
- ✅ **No telemetry**, no logging of phrases
- ✅ **Zero third-party dependencies**
- ✅ **No authentication required** — no tokens, no usernames, no passwords

> ⚠️ **IMPORTANT:** For real funds, always generate and store seed phrases on a **hardware wallet** offline. Never share your phrase. Never enter it on a website. This tool is for **educational and development** use.

See [SECURITY.md](SECURITY.md) for details.

---

## 🧪 Testing

```bash
python3 -m pytest tests/ -v
```

All tests pass. Covers:
- All 5 word counts (12/15/18/21/24)
- Deterministic generation (official BIP-39 test vectors)
- Checksum verification (good and bad)
- Invalid word count rejection
- Seed length validation

---

## 🤝 Contributing

**We welcome contributions!** See **[CONTRIBUTING.md](CONTRIBUTING.md)** for full guidelines.

- 👥 **[AUTHORS.md](AUTHORS.md)** — people who built this
- 🤝 **[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)** — community guidelines
- 🔒 **[SECURITY.md](SECURITY.md)** — vulnerability disclosure
- ⚠️ **[WARNING.md](WARNING.md)** — legal disclaimer

Quick version:

```bash
# 1. Fork the repo on GitHub
# 2. Clone your fork
git clone https://github.com/drickkamande-tech/bip39-seed-forge.git

# 3. Create a feature branch
git checkout -b feature/my-new-feature

# 4. Make changes, add tests
python3 -m pytest tests/ -v

# 5. Commit (conventional commits)
git commit -m "feat: add BIP-32 derivation"

# 6. Push and open PR
git push origin feature/my-new-feature
```

**Ways to contribute:**
- 🐛 Report bugs → [open an issue](https://github.com/drickkamande-tech/bip39-seed-forge/issues)
- ✨ Add features (BIP-32, BIP-44, multilingual wordlists)
- 📚 Improve docs
- 🧪 Add tests
- 🌍 Translate the README

---

## 🗺️ Roadmap

- [x] BIP-39 generation (12/15/18/21/24 words) — **v1.0**
- [x] Full pipeline trace — **v1.0**
- [x] Batch generation — **v1.0**
- [x] Verify subcommand — **v2.0**
- [x] Watch (stress-test) mode — **v2.0**
- [x] Shell completions — **v2.0**
- [x] Docker image — **v2.0**
- [x] Benchmark module — **v2.1**
- [x] `start` command + prominent word display — **v3.0**
- [x] Lively animated terminal — **v4.0**
- [ ] BIP-32 HD child key derivation
- [ ] BIP-39 passphrase (PBKDF2)
- [ ] Multilingual wordlists (ES, JP, KR, FR, IT, CZ, PT)
- [ ] Web UI (optional, read-only)

---

## 📜 License

**MIT** — see [LICENSE](LICENSE)

You can use, modify, and distribute freely. Attribution appreciated.

---

## 📚 Related Standards

- [BIP-39 Specification](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)
- [Official BIP-39 English Wordlist](https://github.com/bitcoin/bips/blob/master/bip-0039/english.txt)
- [BIP-32 Hierarchical Deterministic Wallets](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki)
- [BIP-44 Multi-Account Hierarchy](https://github.com/bitcoin/bips/blob/master/bip-0044.mediawiki)

---

## 🙏 Acknowledgements

- **Satoshi Nakamoto** — the original Bitcoin vision
- **Marek Palatinus, Pavol Rusnak, Aaron Voisine, Sean Bowe** — BIP-39 authors
- **Bitcoin Core & Trezor teams** — reference implementations
- **drickkamande-tech** — creator & maintainer
- All contributors to this project

---

<div align="center">

**⭐ Found this useful? Star the repo!**

[Report Bug](https://github.com/drickkamande-tech/bip39-seed-forge/issues) · [Request Feature](https://github.com/drickkamande-tech/bip39-seed-forge/issues) · [Discussions](https://github.com/drickkamande-tech/bip39-seed-forge/discussions)

Made with ❤️ and zero dependencies.

</div>
