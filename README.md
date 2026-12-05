# password-checker
A small Python tool that rates how strong a password is. It uses the third-party
[`zxcvbn`](https://pypi.org/project/zxcvbn/) library, which estimates how a real
attacker would guess a password (common words, keyboard patterns, repeats, leetspeak)
instead of just counting character rules.