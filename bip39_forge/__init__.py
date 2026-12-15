"""BIP-39 Seed Forge — automated mnemonic generator."""

__version__ = "4.0.0"
__author__ = "BIP-39 Seed Forge Contributors"
__license__ = "MIT"

from .pipeline import BIP39Pipeline, generate_phrase, verify_phrase

__all__ = ["BIP39Pipeline", "generate_phrase", "verify_phrase", "__version__"]
