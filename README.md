# password-checker

[![CI](https://github.com/Matan12B/password-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/Matan12B/password-checker/actions/workflows/ci.yml)

A small Python tool that rates how strong a password is. It uses the third-party
[`zxcvbn`](https://pypi.org/project/zxcvbn/) library, which estimates how a real
attacker would guess a password (common words, keyboard patterns, repeats, leetspeak)
instead of just counting character rules.

## How it works

`zxcvbn` gives every password a score from 0 to 4. The app turns that score into a label:

| Score | Rating      |
|-------|-------------|
| 0     | Very Weak   |
| 1     | Weak        |
| 2     | Fair        |
| 3     | Strong      |
| 4     | Very Strong |

## Installation

Requires Python 3.11 or newer.

```
pip install -r requirements.txt
```

## Usage

```
python3 main.py
```

Type a password to see its strength rating. Type `q` to quit.

```
Password Strength Checker type q to exit
Enter a password to check its strength: 123456
Password Strength: Very Weak
Enter a password to check its strength: q
```

## Running the tests

```
pip install -r requirements-dev.txt
python3 -m pytest
```

To check the code style with the linter:

```
python3 -m ruff check .
```

## Project structure

```
main.py                    # command-line app (input loop)
strength_checker.py        # PasswordStrengthChecker class
tests/                     # pytest unit tests
requirements.txt           # runtime dependencies
requirements-dev.txt       # runtime + test and lint tools
.github/workflows/ci.yml   # GitHub Actions pipeline
```

## CI

A GitHub Actions pipeline runs on every push or merge to `main`. It:

1. Installs the dependencies
2. Lints the code with `ruff`
3. Runs the unit tests with `pytest`

It runs on Python 3.11, 3.12, 3.13 and 3.14 to make sure the app doesn't depend on a single Python version.
