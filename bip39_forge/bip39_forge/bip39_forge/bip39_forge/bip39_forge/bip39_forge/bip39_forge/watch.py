"""Continuous stress-test mode."""

import signal
import sys
import time
from pathlib import Path
from typing import Optional

from .pipeline import BIP39Pipeline


class _Stats:
    def __init__(self):
        self.start = time.time()
        self.count = 0
        self.invalid = 0

    def tick(self, valid: bool):
        self.count += 1
        if not valid:
            self.invalid += 1


def _c(color, text):
    return f"{color}{text}\033[0m" if sys.stdout.isatty() else text


def run_watch(word_count=12, duration=None, target_count=None,
              quiet=False, verbose=False, output=None,
              stats_interval=1.0) -> int:
    pipeline = BIP39Pipeline()
    stats = _Stats()
    stop = {"flag": False}

    def _handler(signum, frame):
        stop["flag"] = True
    signal.signal(signal.SIGINT, _handler)

    fh = open(output, "a", encoding="utf-8") if output else None

    if not quiet:
        print(f"[watch] {word_count}-word | "
              f"duration={duration or '∞'}s | count={target_count or '∞'}")
        print("[watch] Ctrl+C to stop\n")

    last = time.time()
    try:
        while not stop["flag"]:
            if duration and (time.time() - stats.start) >= duration:
                break
            if target_count and stats.count >= target_count:
                break

            r = pipeline.generate(word_count)
            stats.tick(r.valid)

            if fh:
                fh.write(r.phrase + "\n"); fh.flush()
            if verbose:
                print(r.phrase)

            now = time.time()
            if now - last >= stats_interval:
                rate = stats.count / (now - stats.start)
                if not quiet:
                    bar = "█" * min(int(rate / 100), 40)
                    print(f"[watch] {stats.count:>8,} | {rate:>8,.0f} p/s "
                          f"| {now - stats.start:>6.1f}s | {bar}")
                last = now
    except KeyboardInterrupt:
        stop["flag"] = True
    finally:
        if fh:
            fh.close()

    elapsed = time.time() - stats.start
    rate = stats.count / elapsed if elapsed > 0 else 0
    print()
    print("═" * 62)
    print("  WATCH SUMMARY")
    print("═" * 62)
    print(f"  Total:     {stats.count:,}")
    print(f"  Invalid:   {stats.invalid}")
    print(f"  Elapsed:   {elapsed:.2f}s")
    print(f"  Avg rate:  {rate:,.0f} phrases/sec")
    print(f"  Output:    {output if output else '—'}")
    print("═" * 62)
    return 0 if stats.invalid == 0 else 1
