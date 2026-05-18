"""
Тест-раннер для frequency_decrypt.py
Запуск: python test_runner.py

Автоматично перевіряє всі тести у папці tests/:
  - *_cipher.txt   — вхідний шифротекст
  - *_expected.txt — очікуваний вивід алгоритму (попередньо обчислений)
  - *_plain.txt    — оригінальний відкритий текст (для оцінки точності)

Для кожного тесту виводить:
  ✓ PASS / ✗ FAIL   — чи алгоритм детермінований та стабільний
  Accuracy           — відсоток правильно відновлених символів
                       (демонструє ефективність частотного аналізу)
"""

import os
import subprocess
import sys

SCRIPT  = os.path.join(os.path.dirname(__file__), "frequency_decrypt.py")
TESTS   = os.path.join(os.path.dirname(__file__), "tests")

GREEN = "\033[92m"
RED   = "\033[91m"
CYAN  = "\033[96m"
BOLD  = "\033[1m"
DIM   = "\033[2m"
RESET = "\033[0m"


def run_decrypt(cipher_text: str) -> str:
    """Run frequency_decrypt.py on *cipher_text* and return stdout."""
    result = subprocess.run(
        [sys.executable, SCRIPT],
        input=cipher_text,
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result.stdout


def char_accuracy(got: str, reference: str) -> float:
    """Fraction of alphabetic characters that match between *got* and *reference*."""
    pairs = [(a, b) for a, b in zip(got, reference) if b.isalpha()]
    if not pairs:
        return 0.0
    return sum(1 for a, b in pairs if a.upper() == b.upper()) / len(pairs)


def collect_tests() -> list[str]:
    """Return sorted base names for all test groups found in TESTS/."""
    names: set[str] = set()
    for fname in os.listdir(TESTS):
        if fname.endswith("_cipher.txt"):
            names.add(fname[: -len("_cipher.txt")])
    return sorted(names)


def main() -> None:
    print(f"\n{BOLD}{'─' * 60}")
    print("  Frequency-Based Decryption — Test Runner")
    print(f"{'─' * 60}{RESET}\n")

    tests = collect_tests()
    passed = failed = 0

    for name in tests:
        cipher_path   = os.path.join(TESTS, f"{name}_cipher.txt")
        expected_path = os.path.join(TESTS, f"{name}_expected.txt")
        plain_path    = os.path.join(TESTS, f"{name}_plain.txt")

        if not os.path.exists(cipher_path) or not os.path.exists(expected_path):
            print(f"  {RED}⚠ SKIP {name} — missing cipher or expected file{RESET}\n")
            continue

        with open(cipher_path)   as f: cipher   = f.read()
        with open(expected_path) as f: expected = f.read()
        plain = open(plain_path).read() if os.path.exists(plain_path) else None

        try:
            output = run_decrypt(cipher)
        except subprocess.TimeoutExpired:
            print(f"  {RED}✗ TIMEOUT {name}{RESET}\n")
            failed += 1
            continue
        except Exception as exc:
            print(f"  {RED}✗ ERROR {name}: {exc}{RESET}\n")
            failed += 1
            continue

        ok = output == expected
        if ok:
            status = f"{GREEN}✓ PASS{RESET}"
            passed += 1
        else:
            status = f"{RED}✗ FAIL{RESET}"
            failed += 1

        # Accuracy vs original plaintext
        acc_str = ""
        if plain:
            acc = char_accuracy(output, plain)
            bar_len = 20
            filled  = round(acc * bar_len)
            bar     = "█" * filled + "░" * (bar_len - filled)
            acc_str = f"  [{bar}] {acc*100:.1f}% accuracy vs plaintext"

        print(f"  {status}  {CYAN}{name}{RESET}")
        print(f"  {'─' * 56}")
        print(f"  cipher   : {DIM}{cipher[:56].rstrip()}{RESET}")
        print(f"  decrypted: {output[:56].rstrip()}")
        if plain:
            print(f"  original : {plain[:56].rstrip()}")
        if acc_str:
            print(f"{acc_str}")
        if not ok:
            print(f"\n  {RED}Expected: {expected[:80]}{RESET}")
            print(f"  {RED}Got:      {output[:80]}{RESET}")
        print()

    # ── Summary ───────────────────────────────────────────────────────────────
    total = passed + failed
    print(f"{'─' * 60}")
    print(
        f"  Разом: {total}  |  "
        f"{GREEN}Passed: {passed}{RESET}  |  "
        f"{RED}Failed: {failed}{RESET}"
    )
    print(
        f"\n  {DIM}Примітка: accuracy < 100% — це нормально для коротких текстів.\n"
        f"  Простий частотний аналіз дає кращі результати на довших (~1000+ символів).\n"
        f"  Для вищої точності потрібен ітеративний аналіз біграм/триграм.{RESET}"
    )
    print(f"{'─' * 60}\n")

    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
