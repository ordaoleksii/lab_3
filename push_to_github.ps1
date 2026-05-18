# ─────────────────────────────────────────────────────────────
#  Скрипт: залити frequency-analysis на GitHub як новий репо
#  Запуск: правою кнопкою → "Run with PowerShell"
#          або: powershell -ExecutionPolicy Bypass -File push_to_github.ps1
# ─────────────────────────────────────────────────────────────

# Змінити на свій GitHub username
$GITHUB_USER = "ordaoleksii"

# Назва репозиторію (можна змінити)
$REPO_NAME = "lab_3"

Write-Host ""
Write-Host "=== Frequency-Based Decryption → GitHub ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "Крок 1: Створи репозиторій на GitHub:" -ForegroundColor Yellow
Write-Host "  https://github.com/new" -ForegroundColor White
Write-Host "  Repository name: $REPO_NAME" -ForegroundColor White
Write-Host "  Description: Frequency-Based Decryption — frequency analysis cipher cracker" -ForegroundColor White
Write-Host "  Visibility: Public" -ForegroundColor White
Write-Host "  НЕ додавай README / .gitignore / license (вже є у проекті)" -ForegroundColor Red
Write-Host ""
Read-Host "Натисни Enter після того, як створив репозиторій"

# Переходимо у папку проекту
$ProjectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectDir

Write-Host ""
Write-Host "Крок 2: Ініціалізуємо git і пушимо..." -ForegroundColor Yellow

git init
git config user.name "Oleksii"
git config user.email "oleksiy.orda@gmail.com"
git branch -M main
git add .
git commit -m "feat: Frequency-Based Decryption via frequency analysis

Implements a monoalphabetic substitution cipher cracker using
classical frequency analysis (Al-Kindi method, 9th century).

Files:
- frequency_decrypt.py  — core algorithm (frequency counting -> mapping -> decrypt)
- encrypt_demo.py       — demo encryptor for generating test ciphertexts
- test_runner.py        — automated test runner (5 tests)
- tests/                — 5 test cases (pangram, Poe, Dickens, Lincoln, edge case)
- README.md             — theory, algorithm walkthrough, usage examples"

git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
git push -u origin main

Write-Host ""
Write-Host "=== Готово! ===" -ForegroundColor Green
Write-Host "Репозиторій: https://github.com/$GITHUB_USER/$REPO_NAME" -ForegroundColor Cyan
Write-Host ""
