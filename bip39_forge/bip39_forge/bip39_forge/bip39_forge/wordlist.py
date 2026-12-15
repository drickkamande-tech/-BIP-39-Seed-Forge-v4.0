"""Load and verify the official BIP-39 English wordlist."""

import hashlib
import os
import urllib.request

WORDLIST_URL = "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/english.txt"
WORDLIST_SHA256 = "2f5eed53a4727b4bf8880d8f3f199efc90e58503646d9ff8eff3a2ed3b24dbda"
WORDLIST_LOCAL = os.path.join(os.path.dirname(__file__), "english.txt")

_CACHE = None


def load_wordlist(force_reload: bool = False) -> list:
    """Return the 2048-word BIP-39 English wordlist, SHA-256 verified."""
    global _CACHE
    if _CACHE is not None and not force_reload:
        return _CACHE

    if not os.path.exists(WORDLIST_LOCAL):
        print(f"[*] Downloading BIP-39 wordlist → {WORDLIST_LOCAL}")
        try:
            urllib.request.urlretrieve(WORDLIST_URL, WORDLIST_LOCAL)
        except Exception as exc:
            raise RuntimeError(
                f"Could not download wordlist: {exc}\n"
                f"Place the official english.txt at {WORDLIST_LOCAL}"
            )

    with open(WORDLIST_LOCAL, "rb") as fh:
        raw = fh.read()

    digest = hashlib.sha256(raw).hexdigest()
    if digest != WORDLIST_SHA256:
        raise RuntimeError(
            f"Wordlist SHA-256 mismatch!\n expected: {WORDLIST_SHA256}\n got: {digest}"
        )

    words = [l.strip() for l in raw.decode("utf-8").splitlines() if l.strip()]
    if len(words) != 2048:
        raise RuntimeError(f"Wordlist must have 2048 words, got {len(words)}")

    _CACHE = words
    return words
