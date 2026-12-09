#!/usr/bin/env python3
"""
Password Generator
==================

A command-line tool that generates strong, random passwords.

Features
--------
* Choose the password length (8 to 128 characters).
* Choose which character types to include: lowercase, uppercase,
  digits and symbols.
* Guarantees at least one character from every selected type.
* Optional exclusion of look-alike characters (such as O/0 and l/1/I).
* Generate several passwords at once.
* Strength rating for every generated password.
* Uses the `secrets` module, which is designed for security-sensitive
  randomness (unlike `random`, which is not safe for passwords).

How to run
----------
    python password_generator.py

Requires only the Python standard library (Python 3.6+).
"""

import secrets
import string

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Allowed password length limits.
MIN_LENGTH = 8
MAX_LENGTH = 128
DEFAULT_LENGTH = 16

# The maximum number of passwords that can be generated in one go.
MAX_COUNT = 20

# Character sets available to the generator.
LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/"

# Characters that are easy to confuse when read or typed by a human.
AMBIGUOUS = "O0oIl1|`'\""


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------

def print_banner():
    """Print the welcome banner shown when the program starts."""
    print("=" * 44)
    print("          PASSWORD GENERATOR")
    print("=" * 44)
    print("Create strong, random passwords.\n")


def ask_int(prompt, default, minimum, maximum):
    """
    Ask the player for a whole number within a range.

    Pressing Enter without typing anything returns the default value.
    Invalid input is rejected and the question is asked again.

    Args:
        prompt (str): The question to display.
        default (int): Value used when the user just presses Enter.
        minimum (int): Smallest accepted value.
        maximum (int): Largest accepted value.

    Returns:
        int: A valid number within [minimum, maximum].
    """
    while True:
        raw = input(f"{prompt} [{default}]: ").strip()
        if raw == "":
            return default
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if minimum <= value <= maximum:
            return value
        print(f"Please enter a number between {minimum} and {maximum}.")


def ask_yes_no(prompt, default=True):
    """
    Ask a yes/no question.

    Pressing Enter without typing anything returns the default answer.

    Args:
        prompt (str): The question to display.
        default (bool): Answer used when the user just presses Enter.

    Returns:
        bool: True for yes, False for no.
    """
    hint = "Y/n" if default else "y/N"
    while True:
        answer = input(f"{prompt} ({hint}): ").strip().lower()
        if answer == "":
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def ask_options():
    """
    Collect all password settings from the user.

    Keeps asking until at least one character type is selected.

    Returns:
        dict: Settings with the keys "length", "count", "lower", "upper",
        "digits", "symbols" and "avoid_ambiguous".
    """
    length = ask_int("Password length", DEFAULT_LENGTH, MIN_LENGTH, MAX_LENGTH)
    count = ask_int("How many passwords", 1, 1, MAX_COUNT)

    while True:
        print("\nChoose character types to include:")
        lower = ask_yes_no("  Lowercase letters (a-z)", True)
        upper = ask_yes_no("  Uppercase letters (A-Z)", True)
        digits = ask_yes_no("  Digits (0-9)", True)
        symbols = ask_yes_no("  Symbols (!@#$...)", True)

        if lower or upper or digits or symbols:
            break
        print("\nYou must select at least one character type.")

    avoid_ambiguous = ask_yes_no(
        "  Avoid look-alike characters (O, 0, l, 1, I)", False
    )

    return {
        "length": length,
        "count": count,
        "lower": lower,
        "upper": upper,
        "digits": digits,
        "symbols": symbols,
        "avoid_ambiguous": avoid_ambiguous,
    }


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

def build_pools(options):
    """
    Build the list of character pools based on the chosen settings.

    Each selected character type becomes its own pool so the generator
    can guarantee at least one character from every type.

    Args:
        options (dict): Settings returned by ask_options().

    Returns:
        list[str]: One string of allowed characters per selected type.
    """
    pools = []
    if options["lower"]:
        pools.append(LOWERCASE)
    if options["upper"]:
        pools.append(UPPERCASE)
    if options["digits"]:
        pools.append(DIGITS)
    if options["symbols"]:
        pools.append(SYMBOLS)

    # Remove look-alike characters from every pool if requested.
    if options["avoid_ambiguous"]:
        pools = ["".join(c for c in pool if c not in AMBIGUOUS)
                 for pool in pools]

    return pools


def generate_password(length, pools):
    """
    Generate one random password.

    The first characters are picked one from each pool, which guarantees
    every selected type appears at least once. The rest are picked from
    all pools combined. Finally the characters are shuffled so the
    guaranteed ones are not always at the start.

    Args:
        length (int): Total number of characters.
        pools (list[str]): Character pools to draw from.

    Returns:
        str: The generated password.
    """
    # One guaranteed character from each selected type.
    chars = [secrets.choice(pool) for pool in pools]

    # Fill the remaining length from the combined pool.
    combined = "".join(pools)
    chars += [secrets.choice(combined) for _ in range(length - len(chars))]

    # Shuffle securely (Fisher-Yates using secrets.randbelow).
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)


def rate_strength(password):
    """
    Give a simple strength rating based on length and variety.

    The score adds points for length and for each character type used.
    This is a quick guide, not a formal security audit.

    Args:
        password (str): The password to evaluate.

    Returns:
        str: "Weak", "Fair", "Strong" or "Very strong".
    """
    score = 0

    # Points for length.
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    if len(password) >= 24:
        score += 1

    # Points for character variety.
    if any(c in LOWERCASE for c in password):
        score += 1
    if any(c in UPPERCASE for c in password):
        score += 1
    if any(c in DIGITS for c in password):
        score += 1
    if any(c in SYMBOLS for c in password):
        score += 1

    if score <= 3:
        return "Weak"
    if score <= 4:
        return "Fair"
    if score <= 6:
        return "Strong"
    return "Very strong"


def ask_generate_again():
    """
    Ask whether the user wants to generate more passwords.

    Returns:
        bool: True if the user answers yes, False otherwise.
    """
    return ask_yes_no("\nGenerate more passwords", False)


def main():
    """
    Run the program loop.

    Collects settings, generates and displays the passwords, and repeats
    until the user stops. Ctrl+C or end-of-input exits gracefully.
    """
    print_banner()

    try:
        while True:
            options = ask_options()
            pools = build_pools(options)

            print("\nYour password(s):\n")
            for number in range(1, options["count"] + 1):
                password = generate_password(options["length"], pools)
                strength = rate_strength(password)
                print(f"  {number:>2}. {password}   [{strength}]")

            print("\nTip: store passwords in a password manager "
                  "and never reuse them.")

            if not ask_generate_again():
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted.")

    print("\nThanks for using the Password Generator!")


# Only run the program when executed directly, not when imported as a module.
if __name__ == "__main__":
    main()