"""
Frequency-Based Decryption
Difficulty: Medium

Breaks a monoalphabetic substitution cipher using frequency analysis.

A monoalphabetic substitution cipher replaces each plaintext letter with
exactly one fixed ciphertext letter. Because the same letter always maps
to the same cipher letter, the statistical distribution of letter
frequencies is preserved — and that is what we exploit.

English letter frequency order (most → least common):
  E  T  A  O  I  N  S  H  R  D  L  C  U  M  W  F  G  Y  P  B  V  K  J  X  Q  Z

Algorithm:
  1. Count how often each letter appears in the ciphertext.
  2. Sort ciphertext letters by frequency, highest first.
  3. Map the most frequent cipher letter → E (most common English letter),
     second most frequent → T, and so on.
  4. Apply this mapping to decrypt; non-letter characters pass through unchanged.

Input:  ciphertext (one or more lines; letters, spaces, punctuation preserved)
Output: decrypted text with the same line structure
"""

import sys
from collections import Counter


# ── Constants ─────────────────────────────────────────────────────────────────

# English single-letter frequency order, most common → least common.
# Source: https://en.wikipedia.org/wiki/Letter_frequency
EN_FREQ_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"


# ── Core functions ────────────────────────────────────────────────────────────

def build_mapping(ciphertext: str) -> dict[str, str]:
    """
    Analyse ciphertext letter frequencies and build a decryption mapping.

    Steps
    -----
    1. Count occurrences of each letter (A-Z, case-insensitive).
    2. Sort by count descending; ties are broken alphabetically for
       determinism so the same ciphertext always yields the same mapping.
    3. Pair each cipher letter (by rank) with the corresponding letter
       from EN_FREQ_ORDER.

    Returns
    -------
    dict mapping uppercase cipher letter → uppercase plaintext letter.
    """
    freq: Counter[str] = Counter(ch.upper() for ch in ciphertext if ch.isalpha())

    # Sort: primary key = frequency (desc), secondary = alphabetical (asc)
    sorted_cipher = [ch for ch, _ in sorted(freq.items(), key=lambda x: (-x[1], x[0]))]

    mapping: dict[str, str] = {}
    for rank, cipher_char in enumerate(sorted_cipher):
        if rank < len(EN_FREQ_ORDER):
            mapping[cipher_char] = EN_FREQ_ORDER[rank]

    return mapping


def apply_mapping(ciphertext: str, mapping: dict[str, str]) -> str:
    """
    Apply a decryption mapping to *ciphertext*, preserving case and
    passing non-letter characters through unchanged.
    """
    out: list[str] = []
    for ch in ciphertext:
        upper = ch.upper()
        if upper.isalpha() and upper in mapping:
            plain = mapping[upper]
            out.append(plain if ch.isupper() else plain.lower())
        else:
            out.append(ch)
    return "".join(out)


def frequency_decrypt(ciphertext: str) -> str:
    """Full pipeline: compute frequency mapping, then apply it."""
    mapping = build_mapping(ciphertext)
    return apply_mapping(ciphertext, mapping)


def show_stats(ciphertext: str, mapping: dict[str, str]) -> None:
    """
    Print a human-readable frequency table to stderr (for debugging /
    educational demonstration — does not affect stdout output).
    """
    freq: Counter[str] = Counter(ch.upper() for ch in ciphertext if ch.isalpha())
    total = sum(freq.values())
    if total == 0:
        return

    print("\n── Frequency Analysis ───────────────────────────────", file=sys.stderr)
    print(f"  {'Cipher':>6}  {'Count':>6}  {'%':>6}  →  Plain", file=sys.stderr)
    print(f"  {'──────':>6}  {'──────':>6}  {'──────':>6}     ─────", file=sys.stderr)

    for ch, _ in sorted(freq.items(), key=lambda x: (-x[1], x[0])):
        plain = mapping.get(ch, "?")
        pct = freq[ch] / total * 100
        print(f"  {ch:>6}  {freq[ch]:>6}  {pct:>5.1f}%  →  {plain}", file=sys.stderr)

    print("─────────────────────────────────────────────────────\n", file=sys.stderr)


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Decrypt a monoalphabetic substitution cipher via frequency analysis."
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Print frequency analysis table to stderr.",
    )
    args, _ = parser.parse_known_args()

    ciphertext = sys.stdin.read()

    mapping = build_mapping(ciphertext)

    if args.stats:
        show_stats(ciphertext, mapping)

    print(apply_mapping(ciphertext, mapping), end="")


if __name__ == "__main__":
    main()
