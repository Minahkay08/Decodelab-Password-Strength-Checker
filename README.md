# Password Strength Checker

A Python program that evaluates password strength based on basic security requirements.

## Features

The program checks whether a password:

- Is at least 8 characters long
- Contains a number
- Contains a symbol
- Contains an uppercase letter

It then assigns a strength level:

- Weak
- Medium
- Strong

The program also provides suggestions for improving weak passwords.

## How It Works

The program gives one point for each requirement satisfied.

| Score | Strength |
|------:|----------|
| 0–1 | Weak |
| 2 | Medium |
| 3–4 | Strong |

## How to Run

Make sure Python is installed.

Run:

```bash
python password_checker.py