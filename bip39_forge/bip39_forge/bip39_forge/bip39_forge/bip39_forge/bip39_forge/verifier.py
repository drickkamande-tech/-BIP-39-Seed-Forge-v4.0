"""Detailed BIP-39 phrase verification."""

import hashlib
from dataclasses import dataclass, asdict
from typing import List, Optional

from .pipeline import VALID_WORD_COUNTS
from .wordlist import load_wordlist


@dataclass
class VerifyResult:
    phrase: str
    words: List[str]
    word_count: int
    valid: bool
    entropy_hex: Optional[str] = None
    entropy_bits: int = 0
    checksum_bits: int = 0
    checksum_expected: Optional[str] = None
    checksum_actual: Optional[str] = None
    unknown_words: List[str] = None
    error: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["unknown_words"] = d["unknown_words"] or []
        return d


def verify_phrase_detailed(phrase: str) -> VerifyResult:
    words = phrase.strip().lower().split()
    r = VerifyResult(phrase=phrase.strip(), words=words,
                     word_count=len(words), valid=False)

    if not words:
        r.error = "empty phrase"
        return r
    if len(words) not in VALID_WORD_COUNTS:
        r.error = f"invalid word count: {len(words)} (must be 12/15/18/21/24)"
        return r

    wl = load_wordlist()
    idx_map = {w: i for i, w in enumerate(wl)}
    unknown = [w for w in words if w not in idx_map]
    if unknown:
        r.unknown_words = unknown
        r.error = f"unknown word(s): {', '.join(unknown)}"
        return r

    ent_bits, cs_bits = VALID_WORD_COUNTS[len(words)]
    r.entropy_bits, r.checksum_bits = ent_bits, cs_bits

    indices = [idx_map[w] for w in words]
    full = "".join(f"{i:011b}" for i in indices)
    ent_bin, cs_actual = full[:ent_bits], full[ent_bits:]
    ent_bytes = int(ent_bin, 2).to_bytes(ent_bits // 8, "big")
    cs_expected = "".join(
        f"{b:08b}" for b in hashlib.sha256(ent_bytes).digest()
    )[:cs_bits]

    r.entropy_hex = ent_bytes.hex()
    r.checksum_expected = cs_expected
    r.checksum_actual = cs_actual

    if cs_actual == cs_expected:
        r.valid = True
    else:
        r.error = "checksum mismatch"
    return r
