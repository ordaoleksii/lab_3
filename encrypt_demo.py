"""
encrypt_demo.py — Monoalphabetic Substitution Cipher (demo encryptor)

Generates ciphertexts for testing frequency_decrypt.py.
A random permutation of the 26-letter alphabet serves as the key;
the seed makes the key fully reproducible.

Usage
-----
  # Encrypt text from stdin:
  echo "HELLO WORLD" | python encrypt_demo.py 42

  # Encrypt inline text:
  python encrypt_demo.py 42 "HELLO WORLD"

  # Show the key alongside the ciphertext:
  python encrypt_demo.py 42 --show-key "HELLO WORLD"

Output
------
  stdout : ciphertext (same line structure as input)
  stderr : seed + key table (only when --show-key is given)
"""

import random
import string
import sys
import argparse


# ── Key generation ────────────────────────────────────────────────────────────

def generate_key(seed: int) -> dict[str, str]:
    """
    Build a random monoalphabetic substitution key from *seed*.

    Returns
    -------
    dict mapping each uppercase plaintext letter → a unique uppercase
    cipher letter (a bijective permutation of A-Z).
    """
    rng = random.Random(seed)
    alphabet = list(string.ascii_uppercase)
    shuffled = alphabet[:]
    rng.shuffle(shuffled)
    return dict(zip(alphabet, shuffled))


def invert_key(key: dict[str, str]) -> dict[str, str]:
    """Return the inverse mapping (cipher → plain) for decryption."""
    return {v: k for k, v in key.items()}


# ── Encrypt / Decrypt ─────────────────────────────────────────────────────────

def apply_key(text: str, key: dict[str, str]) -> str:
    """
    Apply *key* to *text*, preserving case and passing non-letter
    characters through unchanged.
    """
    out: list[str] = []
    for ch in text:
        upper = ch.upper()
        if upper.isalpha() and upper in key:
            mapped = key[upper]
            out.append(mapped if ch.isupper() else mapped.lower())
        else:
            out.append(ch)
    return "".join(out)


def encrypt(plaintext: str, key: dict[str, str]) -> str:
    return apply_key(plaintext, key)


def decrypt(ciphertext: str, key: dict[str, str]) -> str:
    return apply_key(ciphertext, invert_key(key))


# ── CLI ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Encrypt text with a monoalphabetic substitution cipher."
    )
    parser.add_argument("seed", type=int, help="Integer seed for the random key.")
    parser.add_argument(
        "text",
        nargs="*",
        help="Text to encrypt (reads stdin if omitted).",
    )
    parser.add_argument(
        "--show-key",
        action="store_true",
        help="Print seed and key table to stderr.",
    )
    parser.add_argument(
        "--decrypt",
        action="store_true",
        help="Decrypt instead of encrypt (requires the same seed).",
    )
    args = parser.parse_args()

    plaintext = " ".join(args.text) if args.text else sys.stdin.read()
    key = generate_key(args.seed)

    if args.show_key:
        print(f"Seed : {args.seed}", file=sys.stderr)
        print("Key  : plain → cipher", file=sys.stderr)
        for p in string.ascii_uppercase:
            print(f"         {p}  →  {key[p]}", file=sys.stderr)
        print(file=sys.stderr)

    if args.decrypt:
        print(decrypt(plaintext, key), end="")
    else:
        print(encrypt(plaintext, key), end="")


if __name__ == "__main__":
    main()
