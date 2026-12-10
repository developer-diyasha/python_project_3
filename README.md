# Password Generator

A command-line tool written in Python that generates strong, random passwords. You choose the length and the character types, and the tool rates the strength of every password it creates.

## Features

- Password length from 8 to 128 characters (default 16)
- Choose character types: lowercase, uppercase, digits and symbols
- Guarantees at least one character from every selected type
- Optional exclusion of look-alike characters (`O`, `0`, `l`, `1`, `I` and similar)
- Generate up to 20 passwords at once
- Strength rating for every password (Weak, Fair, Strong, Very strong)
- Uses the `secrets` module, which is designed for security-sensitive randomness
- Input validation, replay support and clean exit with Ctrl+C
<img width="680" height="688" alt="image" src="https://github.com/user-attachments/assets/bcc34c77-360d-4870-b97f-d4ac15a095a3" />

## Requirements

- Python 3.6 or newer
- No third-party packages (standard library only)

## How to Run

```bash
python password_generator.py
```

On some systems you may need to use `python3` instead of `python`.

## How to Use

1. Enter the password length, or press Enter to use the default of 16.
2. Enter how many passwords you want.
3. Answer yes or no for each character type. At least one type must be selected.
4. Choose whether to avoid look-alike characters.
5. The passwords are printed with a strength rating next to each one.
6. Choose whether to generate more, or quit.

Pressing Enter at any question accepts the default shown in brackets.

## Example Session

```
============================================
          PASSWORD GENERATOR
============================================
Create strong, random passwords.

Password length [16]: 16
How many passwords [1]: 2

Choose character types to include:
  Lowercase letters (a-z) (Y/n):
  Uppercase letters (A-Z) (Y/n):
  Digits (0-9) (Y/n):
  Symbols (!@#$...) (Y/n):
  Avoid look-alike characters (O, 0, l, 1, I) (y/N):

Your password(s):

   1. <generated password>   [Very strong]
   2. <generated password>   [Very strong]
```

The generated passwords are random, so the placeholders above stand in for real output.

## Strength Rating

The rating is a quick guide based on length and variety, not a formal security audit.

| Factor                                       | Points      |
|----------------------------------------------|-------------|
| Length of 12 or more                         | +1          |
| Length of 16 or more                         | +1          |
| Length of 24 or more                         | +1          |
| Each character type used (up to 4)           | +1 each     |

| Total points | Rating       |
|--------------|--------------|
| 0-3          | Weak         |
| 4            | Fair         |
| 5-6          | Strong       |
| 7            | Very strong  |

## Project Structure

```
.
├── password_generator.py   # Program source code
└── README.md               # Project documentation
```

## Code Overview

| Function                | Purpose                                                  |
|-------------------------|----------------------------------------------------------|
| `print_banner()`        | Prints the welcome banner                                |
| `ask_int()`             | Asks for a whole number within a range, with a default   |
| `ask_yes_no()`          | Asks a yes/no question, with a default                   |
| `ask_options()`         | Collects all settings from the user                      |
| `build_pools()`         | Builds the character pools from the chosen settings      |
| `generate_password()`   | Generates one password and shuffles it securely          |
| `rate_strength()`       | Returns a strength rating for a password                 |
| `ask_generate_again()`  | Asks whether to generate more passwords                  |
| `main()`                | Runs the program loop                                    |

## Customization

- **Change length limits:** edit `MIN_LENGTH`, `MAX_LENGTH` and `DEFAULT_LENGTH` at the top of `password_generator.py`.
- **Change the symbol set:** edit the `SYMBOLS` string.
- **Change the look-alike characters:** edit the `AMBIGUOUS` string.
- **Change the maximum batch size:** edit `MAX_COUNT`.

## Security Notes

- Passwords are generated with `secrets`, not `random`, because `random` is predictable and unsuitable for passwords.
- Passwords are only printed to the screen. Nothing is saved to disk or sent anywhere.
- Store your passwords in a password manager and never reuse them across accounts.
