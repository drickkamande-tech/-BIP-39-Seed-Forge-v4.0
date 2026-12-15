"""
Command-line interface for BIP-39 Seed Forge v4.0.

Same functionality as v3.0 — only the terminal presentation is upgraded:
  • live math is visible as it happens
  • progress bars, spinners, animated bits
  • highlighted pipeline stages
  • final words displayed BIG and copy-ready

No tokens. No usernames. No passwords. Just run it.
"""

import argparse
import json
import sys
import time
from pathlib import Path

from . import __version__
from .pipeline import BIP39Pipeline, VALID_WORD_COUNTS


# ============================================================
# ANSI color palette (auto-disables when piped)
# ============================================================
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    ITALIC  = "\033[3m"
    UNDER   = "\033[4m"
    BLINK   = "\033[5m"
    CYAN    = "\033[38;5;51m"
    GREEN   = "\033[38;5;46m"
    YELLOW  = "\033[38;5;226m"
    ORANGE  = "\033[38;5;208m"
    RED     = "\033[38;5;196m"
    MAGENTA = "\033[38;5;201m"
    BLUE    = "\033[38;5;33m"
    PURPLE  = "\033[38;5;141m"
    WHITE   = "\033[38;5;231m"
    GREY    = "\033[38;5;245m"

    @staticmethod
    def on():
        return sys.stdout.isatty()


def _c(color, text):
    return f"{color}{text}{C.RESET}" if C.on() else text


# ============================================================
# v4.0 BANNER — animated, lively
# ============================================================
BANNER = r"""
{cyan}██████╗ ██╗██████╗ ██████╗  ██████╗     ███████╗ ██████╗ ██████╗  ██████╗ ███████╗
{cyan}██╔══██╗██║██╔══██╗╚════██╗██╔════╝     ██╔════╝██╔═══██╗██╔══██╗██╔════╝ ██╔════╝
{cyan}██████╔╝██║██████╔╝ █████╔╝███████╗     █████╗  ██║   ██║██████╔╝██║  ███╗█████╗
{cyan}██╔══██╗██║██╔═══╝  ╚═══██╗██╔══██╗     ██╔══╝  ██║   ██║██╔══██╗██║   ██║██╔══╝
{cyan}██████╔╝██║██║     ██████╔╝╚██████╔╝    ██║     ╚██████╔╝██║  ██║╚██████╔╝███████╗
{cyan}╚═════╝ ╚═╝╚═╝     ╚═════╝  ╚═════╝     ╚═╝      ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝{reset}

  {yellow}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{reset}
  {green}{bold}   ▶  BIP-39 SEED FORGE  •  v{version}  •  CRYPTOGRAPHIC MATH ENGINE{reset}
  {yellow}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{reset}
  {grey}        auto · verified · zero deps · 12/15/18/21/24 words{reset}
"""


def print_banner():
    print(BANNER.format(
        cyan=C.CYAN, green=C.GREEN, yellow=C.YELLOW,
        grey=C.GREY, bold=C.BOLD, version=__version__, reset=C.RESET
    ))


# ============================================================
# LIVE ANIMATION HELPERS
# ============================================================
def _animate_step(label, frames, delay=0.07):
    """Short spinner animation for one stage."""
    if not C.on():
        print(f"  {_c(C.GREY, '→')} {label}")
        return
    for f in frames:
        sys.stdout.write(f"\r  {_c(C.CYAN, '→')} {label}  {f} ")
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(f"\r  {_c(C.CYAN, '→')} {label}  {_c(C.GREEN, '✓')}  \n")
    sys.stdout.flush()


def _progress_bar(done, total, width=38, color=C.GREEN):
    pct = done / total if total else 0
    filled = int(pct * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"{_c(color, bar)} {_c(C.BOLD, f'{int(pct*100):>3d}%')}"


def _print_bits_animated(bits, color=C.ORANGE, chunk=8, delay=0.012):
    """Show a long binary string scrolling in."""
    if not C.on() or len(bits) < 120:
        print(f"      {_c(color, bits)}")
        return
    buf = ""
    for i in range(0, len(bits), chunk):
        buf += bits[i:i+chunk] + " "
        if i % (chunk * 8) == 0:
            sys.stdout.write(f"      {_c(color, buf.rstrip())}\r")
            sys.stdout.flush()
            time.sleep(delay)
    print(f"      {_c(color, bits)}")


# ============================================================
# THE BIG FINAL DISPLAY — your 12 words
# ============================================================
def display_words(result, idx=None, total=None):
    """Show the final words BIG, numbered, color-coded."""
    wc = result.word_count
    title = "  YOUR SEED PHRASE  "
    if idx and total and total > 1:
        title = f"  PHRASE #{idx} OF {total}  "

    CY = C.CYAN
    YE = C.YELLOW
    GR = C.GREEN
    DIM = C.DIM
    RS = C.RESET

    top = "╔" + "═" * 66 + "╗"
    mid = "╠" + "═" * 66 + "╣"
    bot = "╚" + "═" * 66 + "╝"

    print()
    print(_c(CY, top))
    print(_c(CY, "║") + _c(YE + C.BOLD, title.center(66)) + _c(CY, "║"))
    print(_c(CY, mid))

    # 3-column grid
    cols = 3
    rows = (wc + cols - 1) // cols
    col_width = 21

    for row in range(rows):
        line = ""
        for col in range(cols):
            i = row + col * rows
            if i >= wc:
                line += " " * col_width
                continue
            word = result.words[i]
            num = f"{i+1:>2}."
            cell = f"{_c(DIM, num)} {_c(GR + C.BOLD, word)}"
            visible = len(num) + 1 + len(word)
            pad = col_width - visible
            line += cell + (" " * max(pad, 1))
        print(_c(CY, "║") + " " + line.ljust(66) + _c(CY, "║"))

    print(_c(CY, mid))
    meta = (f"  Entropy: {result.entropy_bits} bits  │  "
            f"Checksum: {result.checksum_bits} bits  │  "
            f"Words: {wc}  │  ")
    valid = _c(GR + C.BOLD, "✓ VERIFIED") if result.valid else _c(C.RED + C.BOLD, "✗ INVALID")
    pad = 66 - len(meta) - 10
    print(_c(CY, "║") + " " + meta + valid + " " * max(pad, 1) + _c(CY, "║"))
    print(_c(CY, bot))


# ============================================================
# SUBCOMMAND: start  —  THE STAR COMMAND (lively math)
# ============================================================
def cmd_start(args) -> int:
    if not args.no_banner:
        print_banner()

    pipeline = BIP39Pipeline()
    wc = args.words
    ent_bits, cs_bits = VALID_WORD_COUNTS[wc]

    # ── configuration block ──
    print()
    print(_c(C.MAGENTA + C.BOLD, "  ┌─ CALCULATION CONFIG ────────────────────────────────────────────┐"))
    print(f"  │  {_c(C.GREY, 'Word count')}    {_c(C.YELLOW, str(wc))}")
    print(f"  │  {_c(C.GREY, 'Entropy')}       {_c(C.YELLOW, f'{ent_bits} bits')}")
    print(f"  │  {_c(C.GREY, 'Checksum')}      {_c(C.YELLOW, f'{cs_bits} bits')}")
    print(f"  │  {_c(C.GREY, 'Phrases')}       {_c(C.YELLOW, str(args.count))}")
    print(f"  │  {_c(C.GREY, 'Seed source')}   {_c(C.YELLOW, args.seed or 'OS CSPRNG')}")
    print(_c(C.MAGENTA + C.BOLD, "  └──────────────────────────────────────────────────────────────────┘"))
    print()

    results = []
    for i in range(args.count):
        if args.count > 1:
            print(_c(C.CYAN + C.BOLD, f"  ══ PHRASE {i+1} OF {args.count} ══"))

        # ── STAGE 1: entropy ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 1/7 · ENTROPY ────────────────────────────────────────┐"))
        _animate_step("Reading OS CSPRNG", ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧"])
        t0 = time.perf_counter()
        r = pipeline.generate(wc, entropy_hex=args.seed if args.seed and args.count == 1 else None)
        dt = (time.perf_counter() - t0) * 1000
        print(f"  │  {_c(C.GREY, 'hex')}      {_c(C.GREEN, r.entropy_hex)}")
        print(f"  │  {_c(C.GREY, 'time')}     {_c(C.CYAN, f'{dt:.2f} ms')}")
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 2: SHA-256 ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 2/7 · SHA-256 CHECKSUM ───────────────────────────────┐"))
        _animate_step("Hashing entropy", ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧"])
        print(f"  │  {_c(C.GREY, 'hash')}     {_c(C.CYAN, r.sha256_hex[:64])}")
        print(f"  │  {_c(C.GREY, 'take')}     {_c(C.YELLOW, f'first {cs_bits} bits')} = "
              f"{_c(C.GREEN + C.BOLD, r.checksum_hex_bits)}")
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 3: concatenate ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 3/7 · CONCATENATE BITS ───────────────────────────────┐"))
        print(f"  │  {_c(C.GREY, 'entropy')}   {_c(C.ORANGE, r.entropy_bits)} bits")
        print(f"  │  {_c(C.GREY, 'checksum')}  + {_c(C.YELLOW, r.checksum_bits)} bits")
        print(f"  │  {_c(C.GREY, 'total')}     = {_c(C.GREEN + C.BOLD, r.entropy_bits + r.checksum_bits)} bits")
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 4: full bits ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 4/7 · FULL BITSTRING ({wc*11} bits) ──────────────────────────┐"))
        _print_bits_animated(r.full_bits)
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 5: slicing ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 5/7 · SLICE INTO {wc} × 11-BIT CHUNKS ───────────────────┐"))
        for j in range(wc):
            chunk = r.full_bits[j*11:(j+1)*11]
            print(f"  │  {_c(C.GREY, f'chunk {j+1:>2}')}  {_c(C.ORANGE, chunk)} "
                  f"→ {_c(C.YELLOW, f'{r.indices[j]:>4d}')}  "
                  f"→ {_c(C.GREEN + C.BOLD, r.words[j])}")
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 6: verify ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 6/7 · VERIFY CHECKSUM ────────────────────────────────┐"))
        _animate_step("Re-deriving entropy from words",
                      ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧"], delay=0.06)
        if r.valid:
            print(f"  │  {_c(C.GREEN + C.BOLD, '✓ CHECKSUM MATCHES — PHRASE VALID')}")
        else:
            print(f"  │  {_c(C.RED + C.BOLD, '✗ CHECKSUM FAILED')}")
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))

        # ── STAGE 7: display ──
        print(_c(C.BOLD, f"\n  ┌─ STAGE 7/7 · YOUR SEED PHRASE ───────────────────────────────┐"))
        print(_c(C.BOLD, "  └──────────────────────────────────────────────────────────────┘"))
        display_words(r, idx=i+1 if args.count > 1 else None,
                      total=args.count if args.count > 1 else None)

        # ── Extra metadata ──
        print()
        print(f"  {_c(C.GREY, 'Entropy hex')}   {_c(C.CYAN, r.entropy_hex)}")
        print(f"  {_c(C.GREY, 'Indices')}       {_c(C.ORANGE, str(r.indices))}")
        print(f"  {_c(C.GREY, 'Full phrase')}   {_c(C.GREEN, r.phrase)}")
        print()

        results.append(r)

    # save file if requested
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            for r in results:
                fh.write(r.phrase + "\n")
        print(_c(C.GREEN + C.BOLD, f"  [✓] Saved {len(results)} phrase(s) → {args.output}"))
        print()

    print(_c(C.CYAN + C.BOLD, "  ╔" + "═" * 64 + "╗"))
    print(_c(C.CYAN + C.BOLD,
        f"  ║  {_c(C.GREEN, '✓')} COMPLETE — {len(results)} phrase(s) generated "
        f"in {_c(C.YELLOW, str(round(sum(r.entropy_bits for r in results)/1000, 2)))}ms"
        .ljust(78) + "║"))
    print(_c(C.CYAN + C.BOLD, "  ╚" + "═" * 64 + "╝"))
    print()
    return 0


# ============================================================
# SUBCOMMAND: generate (same as start but no animations)
# ============================================================
def cmd_generate(args) -> int:
    if args.seed is not None:
        ent_bits, _ = VALID_WORD_COUNTS[args.words]
        try:
            raw = bytes.fromhex(args.seed)
        except ValueError:
            print(_c(C.RED, "[!] --seed is not valid hex"), file=sys.stderr)
            return 2
        if len(raw) * 8 != ent_bits:
            print(_c(C.RED, f"[!] --seed must be {ent_bits} bits; got {len(raw)*8}"),
                  file=sys.stderr)
            return 2

    if not args.quiet and not args.no_banner:
        print_banner()

    p = BIP39Pipeline()
    results = ([p.generate(args.words, entropy_hex=args.seed)] if args.seed is not None
               else [p.generate(args.words) for _ in range(args.count)])

    if args.format == "json":
        print(json.dumps([r.to_dict() for r in results], indent=2))
    elif args.format == "csv":
        print("word_count,phrase,entropy_hex,valid")
        for r in results:
            print(f'{r.word_count},"{r.phrase}",{r.entropy_hex},{r.valid}')
    elif args.quiet:
        for r in results:
            print(r.phrase)
    else:
        for i, r in enumerate(results, 1):
            display_words(r, idx=i, total=len(results))
            if args.verbose:
                print(f"\n  entropy:  {r.entropy_hex}")
                print(f"  sha256:   {r.sha256_hex}")
                print(f"  checksum: {r.checksum_hex_bits}")
                print(f"  indices:  {r.indices}\n")

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            if args.format == "json":
                fh.write(json.dumps([r.to_dict() for r in results], indent=2))
            else:
                for r in results:
                    fh.write(r.phrase + "\n")
        if not args.quiet:
            print(_c(C.GREEN, f"\n[✓] Written to {args.output}"))
    return 0


# ============================================================
# SUBCOMMAND: verify
# ============================================================
def cmd_verify(args) -> int:
    from .verifier import verify_phrase_detailed
    phrase = args.phrase.strip()
    if not phrase and args.file:
        phrase = Path(args.file).read_text(encoding="utf-8").strip()
    if not phrase:
        print(_c(C.RED, "[!] No phrase provided"), file=sys.stderr)
        return 2

    r = verify_phrase_detailed(phrase)

    if args.format == "json":
        print(json.dumps(r.to_dict(), indent=2))
        return 0 if r.valid else 1

    if r.valid:
        print(_c(C.GREEN + C.BOLD, "\n  ✓ VALID"))
    else:
        print(_c(C.RED + C.BOLD, "\n  ✗ INVALID"))
        print(f"  Error: {r.error}")
        if r.unknown_words:
            print(f"  Unknown words: {', '.join(r.unknown_words)}")

    if not args.quiet:
        print(f"\n  Words:        {r.word_count}")
        print(f"  Entropy:      {r.entropy_bits} bits")
        print(f"  Entropy hex:  {r.entropy_hex or '—'}")
        print(f"  Checksum exp: {r.checksum_expected or '—'}")
        print(f"  Checksum act: {r.checksum_actual or '—'}")
    return 0 if r.valid else 1


# ============================================================
# SUBCOMMAND: watch
# ============================================================
def cmd_watch(args) -> int:
    from .watch import run_watch
    if not args.no_banner and not args.quiet:
        print_banner()
    return run_watch(
        word_count=args.words,
        duration=args.duration,
        target_count=args.count,
        quiet=args.quiet,
        verbose=args.verbose,
        output=args.output,
        stats_interval=args.stats_interval,
    )


# ============================================================
# SUBCOMMAND: benchmark
# ============================================================
def cmd_benchmark(args) -> int:
    from .benchmark import benchmark, benchmark_all, benchmark_components
    if args.components:
        print(_c(C.BOLD, "\nComponent timings (12-word)\n"))
        print(f"  {'Stage':<12} {'Time (µs)':>12}")
        print(f"  {'─'*12} {'─'*12}")
        for k, us in benchmark_components(args.count).items():
            print(f"  {k:<12} {us:>12.2f}")
        return 0
    results = benchmark_all(args.count) if args.all else [benchmark(args.words, args.count)]
    if args.format == "json":
        print(json.dumps([r.to_dict() for r in results], indent=2))
        return 0
    print(_c(C.BOLD, f"\nBenchmark — {args.count} phrases/run\n"))
    print(f"  {'Words':>6} {'Entropy':>9} {'Time':>10} {'Phrases/sec':>14} {'µs/ph':>10} {'MB/s':>8}")
    print(f"  {'─'*6} {'─'*9} {'─'*10} {'─'*14} {'─'*10} {'─'*8}")
    for r in results:
        print(f"  {r.word_count:>6} {r.entropy_bits:>7}b {r.total_seconds:>9.4f}s "
              f"{r.phrases_per_sec:>14,.0f} {r.us_per_phrase:>10.2f} "
              f"{r.bytes_per_sec/1e6:>8.2f}")
    print()
    return 0


# ============================================================
# PARSER
# ============================================================
def _add_generate_flags(p):
    p.add_argument("--words", type=int, default=12, choices=sorted(VALID_WORD_COUNTS))
    p.add_argument("--count", type=int, default=1)
    p.add_argument("--output", type=Path, default=None)
    p.add_argument("--format", choices=["text", "json", "csv"], default="text")
    p.add_argument("--quiet", action="store_true")
    p.add_argument("--verbose", action="store_true")
    p.add_argument("--no-banner", action="store_true")
    p.add_argument("--seed", type=str, default=None)


def build_parser():
    p = argparse.ArgumentParser(
        prog="bip39-forge",
        description="Automated BIP-39 mnemonic generator — v4.0 (lively terminal)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  bip39-forge start                              ← THE STAR COMMAND (lively math!)
  bip39-forge start --words 24                   ← 24-word phrase
  bip39-forge start --words 12 --count 3         ← 3 phrases
  bip39-forge                                     ← quick default
  bip39-forge verify "abandon ability ..."       ← validate phrase
  bip39-forge watch --words 12 --duration 5      ← stress-test
  bip39-forge benchmark --all                    ← measure speed
        """,
    )
    p.add_argument("--version", action="version", version=f"bip39-forge {__version__}")
    sub = p.add_subparsers(dest="command", metavar="COMMAND")

    s = sub.add_parser("start", aliases=["s", "run"],
                       help="Start full pipeline — lively math display")
    _add_generate_flags(s)
    s.set_defaults(func=cmd_start)

    g = sub.add_parser("generate", aliases=["gen", "g"],
                       help="Generate phrases (like start, quieter)")
    _add_generate_flags(g)
    g.set_defaults(func=cmd_generate)

    v = sub.add_parser("verify", aliases=["check", "v"],
                       help="Verify an existing phrase")
    v.add_argument("phrase", nargs="?", default="")
    v.add_argument("--file", type=Path, default=None)
    v.add_argument("--format", choices=["text", "json"], default="text")
    v.add_argument("--quiet", action="store_true")
    v.set_defaults(func=cmd_verify)

    w = sub.add_parser("watch", aliases=["w"],
                       help="Continuous stress-test mode")
    w.add_argument("--words", type=int, default=12, choices=sorted(VALID_WORD_COUNTS))
    w.add_argument("--duration", type=float, default=None)
    w.add_argument("--count", type=int, default=None)
    w.add_argument("--output", type=Path, default=None)
    w.add_argument("--stats-interval", type=float, default=1.0)
    w.add_argument("--quiet", action="store_true")
    w.add_argument("--verbose", action="store_true")
    w.add_argument("--no-banner", action="store_true")
    w.set_defaults(func=cmd_watch)

    b = sub.add_parser("benchmark", aliases=["bench", "b"],
                       help="Measure generation speed")
    b.add_argument("--words", type=int, default=12, choices=sorted(VALID_WORD_COUNTS))
    b.add_argument("--count", type=int, default=1000)
    b.add_argument("--all", action="store_true")
    b.add_argument("--components", action="store_true")
    b.add_argument("--format", choices=["text", "json"], default="text")
    b.set_defaults(func=cmd_benchmark)

    return p


KNOWN_SUBCOMMANDS = {"start", "s", "run", "generate", "gen", "g",
                     "verify", "check", "v", "watch", "w", "benchmark", "bench", "b"}


def main(argv=None) -> int:
    raw = list(sys.argv[1:] if argv is None else argv)
    if not raw or (raw[0].startswith("-") and raw[0] not in ("-h", "--help")):
        raw = ["start"] + raw
    parser = build_parser()
    args = parser.parse_args(raw)
    if not hasattr(args, "func"):
        args = parser.parse_args(["start"] + raw)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
