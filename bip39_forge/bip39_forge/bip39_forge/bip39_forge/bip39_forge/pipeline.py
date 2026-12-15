"""Core BIP-39 cryptographic pipeline."""

import hashlib
import secrets
from dataclasses import dataclass, asdict
from typing import Optional, List

from .wordlist import load_wordlist

VALID_WORD_COUNTS = {
    12: (128, 4),
    15: (160, 5),
    18: (192, 6),
    21: (224, 7),
    24: (256, 8),
}


@dataclass
class PhraseResult:
    words: List[str]
    word_count: int
    entropy_hex: str
    entropy_bits: int
    checksum_bits: int
    checksum_hex_bits: str
    full_bits: str
    indices: List[int]
    sha256_hex: str
    valid: bool

    @property
    def phrase(self) -> str:
        return " ".join(self.words)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["phrase"] = self.phrase
        return d


class BIP39Pipeline:
    """Exact BIP-39 algorithm."""

    def __init__(self, wordlist: Optional[list] = None):
        self.words = wordlist if wordlist is not None else load_wordlist()
        if len(self.words) != 2048:
            raise ValueError("Wordlist must have exactly 2048 words")

    def generate(self, word_count: int = 12,
                 entropy_hex: Optional[str] = None) -> PhraseResult:
        if word_count not in VALID_WORD_COUNTS:
            raise ValueError(
                f"word_count must be one of {sorted(VALID_WORD_COUNTS)}; got {word_count}"
            )
        ent_bits, cs_bits = VALID_WORD_COUNTS[word_count]

        if entropy_hex is not None:
            entropy = bytes.fromhex(entropy_hex)
            if len(entropy) * 8 != ent_bits:
                raise ValueError(
                    f"Entropy hex must be {ent_bits} bits; got {len(entropy)*8}"
                )
        else:
            entropy = secrets.token_bytes(ent_bits // 8)

        entropy_bits = "".join(f"{b:08b}" for b in entropy)
        sha = hashlib.sha256(entropy).digest()
        sha_hex = sha.hex()
        sha_bits = "".join(f"{b:08b}" for b in sha)
        checksum_bits = sha_bits[:cs_bits]

        full_bits = entropy_bits + checksum_bits
        assert len(full_bits) == word_count * 11

        indices = [
            int(full_bits[i * 11:(i + 1) * 11], 2)
            for i in range(word_count)
        ]
        words = [self.words[i] for i in indices]
        valid = self.verify(words)

        return PhraseResult(
            words=words,
            word_count=word_count,
            entropy_hex=entropy.hex(),
            entropy_bits=ent_bits,
            checksum_bits=cs_bits,
            checksum_hex_bits=checksum_bits,
            full_bits=full_bits,
            indices=indices,
            sha256_hex=sha_hex,
            valid=valid,
        )

    def verify(self, words: List[str]) -> bool:
        try:
            if not words or len(words) not in VALID_WORD_COUNTS:
                return False
            ent_bits, cs_bits = VALID_WORD_COUNTS[len(words)]
            word_index = {w: i for i, w in enumerate(self.words)}
            indices = [word_index[w] for w in words]
            full_bits = "".join(f"{i:011b}" for i in indices)
            entropy_bits = full_bits[:ent_bits]
            checksum_bits = full_bits[ent_bits:]
            entropy = int(entropy_bits, 2).to_bytes(ent_bits // 8, "big")
            expected = "".join(
                f"{b:08b}" for b in hashlib.sha256(entropy).digest()
            )[:cs_bits]
            return checksum_bits == expected
        except Exception:
            return False


def generate_phrase(word_count: int = 12,
                    entropy_hex: Optional[str] = None) -> PhraseResult:
    return BIP39Pipeline().generate(word_count=word_count, entropy_hex=entropy_hex)


def verify_phrase(phrase: str) -> bool:
    return BIP39Pipeline().verify(phrase.split())
