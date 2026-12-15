import pytest
from bip39_forge.pipeline import BIP39Pipeline, VALID_WORD_COUNTS


@pytest.fixture(scope="module")
def pipeline():
    return BIP39Pipeline()


@pytest.mark.parametrize("wc", sorted(VALID_WORD_COUNTS))
def test_all_word_counts(pipeline, wc):
    r = pipeline.generate(wc)
    assert r.word_count == wc
    assert len(r.words) == wc
    assert r.valid is True
    assert len(r.full_bits) == wc * 11


def test_deterministic(pipeline):
    entropy = "00" * 16
    r1 = pipeline.generate(12, entropy_hex=entropy)
    r2 = pipeline.generate(12, entropy_hex=entropy)
    assert r1.phrase == r2.phrase
    assert r1.phrase == "abandon ability able about above absent absorb abstract absurd abuse access accident"


def test_verify_known_good(pipeline):
    phrase = "abandon ability able about above absent absorb abstract absurd abuse access accident"
    assert pipeline.verify(phrase.split()) is True


def test_verify_known_bad(pipeline):
    phrase = "abandon ability able about above absent absorb abstract absurd abuse access ability"
    assert pipeline.verify(phrase.split()) is False


def test_invalid_word_count(pipeline):
    with pytest.raises(ValueError):
        pipeline.generate(13)


def test_seed_length_mismatch(pipeline):
    with pytest.raises(ValueError):
        pipeline.generate(12, entropy_hex="00" * 20)
