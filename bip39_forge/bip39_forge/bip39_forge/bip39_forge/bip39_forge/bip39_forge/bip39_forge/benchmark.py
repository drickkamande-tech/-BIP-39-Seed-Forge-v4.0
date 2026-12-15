"""Benchmark module."""

import time
import statistics
import platform
import os
from dataclasses import dataclass, asdict
from typing import List, Dict

from .pipeline import BIP39Pipeline, VALID_WORD_COUNTS


@dataclass
class BenchResult:
    word_count: int
    phrases: int
    total_seconds: float
    phrases_per_sec: float
    us_per_phrase: float
    bytes_per_sec: float
    entropy_bits: int
    python_version: str
    platform: str
    cpu_count: int

    def to_dict(self):
        return asdict(self)


def _sys():
    return {
        "python_version": platform.python_version(),
        "platform": f"{platform.system()} {platform.release()}",
        "cpu_count": os.cpu_count() or 1,
    }


def benchmark(word_count=12, phrases=1000) -> BenchResult:
    if word_count not in VALID_WORD_COUNTS:
        raise ValueError(f"word_count must be one of {sorted(VALID_WORD_COUNTS)}")
    p = BIP39Pipeline()
    ent_bits, _ = VALID_WORD_COUNTS[word_count]
    for _ in range(10):
        p.generate(word_count)
    t0 = time.perf_counter()
    for _ in range(phrases):
        p.generate(word_count)
    elapsed = time.perf_counter() - t0
    pps = phrases / elapsed
    us = (elapsed / phrases) * 1_000_000
    bps = pps * (ent_bits // 8)
    return BenchResult(word_count, phrases, elapsed, pps, us, bps,
                       ent_bits, **_sys())


def benchmark_all(phrases=1000) -> List[BenchResult]:
    return [benchmark(wc, phrases) for wc in sorted(VALID_WORD_COUNTS)]


def benchmark_components(phrases=1000) -> Dict[str, float]:
    import hashlib, secrets
    from .wordlist import load_wordlist
    wl = load_wordlist()
    times = {k: [] for k in ("entropy", "sha256", "slice", "lookup", "verify")}
    pipe = BIP39Pipeline(wl)
    for _ in range(phrases):
        t = time.perf_counter(); e = secrets.token_bytes(16); times["entropy"].append(time.perf_counter()-t)
        t = time.perf_counter(); h = hashlib.sha256(e).digest(); times["sha256"].append(time.perf_counter()-t)
        t = time.perf_counter()
        full = "".join(f"{b:08b}" for b in e) + "".join(f"{b:08b}" for b in h)[:4]
        idx = [int(full[i*11:(i+1)*11], 2) for i in range(12)]
        times["slice"].append(time.perf_counter()-t)
        t = time.perf_counter(); words = [wl[i] for i in idx]; times["lookup"].append(time.perf_counter()-t)
        t = time.perf_counter(); pipe.verify(words); times["verify"].append(time.perf_counter()-t)
    return {k: statistics.mean(v) * 1_000_000 for k, v in times.items()}
