from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bip39-seed-forge",
    version="4.0.0",
    author="BIP-39 Seed Forge Contributors",
    description="Automated BIP-39 mnemonic generator — lively terminal with visible math. Zero dependencies.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/drickkamande-tech/bip39-seed-forge",
    project_urls={
        "Homepage":      "https://github.com/drickkamande-tech/bip39-seed-forge",
        "Documentation": "https://github.com/drickkamande-tech/bip39-seed-forge/blob/main/README.md",
        "Source":        "https://github.com/drickkamande-tech/bip39-seed-forge",
        "Bug Reports":   "https://github.com/drickkamande-tech/bip39-seed-forge/issues",
        "Discussions":   "https://github.com/drickkamande-tech/bip39-seed-forge/discussions",
        "Changelog":     "https://github.com/drickkamande-tech/bip39-seed-forge/blob/main/CHANGELOG.md",
        "BIP-39 Spec":   "https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki",
    },
    keywords=[
        "bip39", "bitcoin", "cryptography", "seed-phrase", "mnemonic",
        "wallet", "python", "cli", "terminal", "security", "hd-wallet",
        "entropy", "sha256", "checksum", "zero-dependencies",
    ],
    packages=find_packages(),
    include_package_data=True,
    package_data={"bip39_forge": ["english.txt"]},
    python_requires=">=3.8",
    install_requires=[],
    entry_points={"console_scripts": ["bip39-forge=bip39_forge.cli:main"]},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security :: Cryptography",
        "Environment :: Console",
    ],
)
