"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.2 - Text Forensics & Password Policy Auditor
"""

import re
import string


def analyze_paragraph(text: str) -> dict:
    """Analyze a paragraph using string slicing and built-in string methods."""
    stripped = text.strip()
    raw_words = stripped.split() if stripped else []

    # Clean punctuation around tokens for word/palindrome checks
    clean_words = [w.strip(string.punctuation) for w in raw_words]
    clean_words = [w for w in clean_words if w]

    # Count sentences ending with '.', '!', or '?' (ignoring dots inside emails/domains/decimals)
    sentence_ends = re.findall(r"[.!?]+(?=\s|$)", stripped)
    sentence_count = len(sentence_ends)
    if stripped and sentence_count == 0:
        sentence_count = 1

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    space_count = 0
    special_count = 0

    for ch in text:
        if ch.isupper():
            uppercase_count += 1
        elif ch.islower():
            lowercase_count += 1
        elif ch.isdigit():
            digit_count += 1
        elif ch.isspace():
            space_count += 1
        else:
            special_count += 1

    # Palindrome words using string slicing [::-1] (minimum length 2)
    palindrome_words = []
    seen = set()
    for word in clean_words:
        lower_w = word.lower()
        if len(lower_w) >= 2 and lower_w == lower_w[::-1] and lower_w not in seen:
            palindrome_words.append(word)
            seen.add(lower_w)

    # Reversed words using slicing
    reversed_words = [word[::-1] for word in raw_words]

    # Masked preview for emails and 10-digit phone numbers
    masked_text = mask_sensitive_data(text)

    return {
        "word_count": len(clean_words),
        "sentence_count": sentence_count,
        "uppercase": uppercase_count,
        "lowercase": lowercase_count,
        "digits": digit_count,
        "spaces": space_count,
        "special": special_count,
        "total_chars": len(text),
        "palindromes": palindrome_words,
        "reversed_preview": " ".join(reversed_words),
        "masked_preview": masked_text,
    }


def mask_email(match: re.Match) -> str:
    """Mask an email address leaving the first character and domain visible."""
    email = match.group(0)
    at_idx = email.find("@")
    local_part = email[:at_idx]
    domain_part = email[at_idx:]
    if len(local_part) <= 2:
        masked_local = local_part[0] + "*" * (len(local_part) - 1)
    else:
        masked_local = local_part[0] + "*" * (len(local_part) - 2) + local_part[-1]
    return masked_local + domain_part


def mask_phone(match: re.Match) -> str:
    """Mask a phone number leaving only the last 4 digits visible."""
    digits = match.group(0)
    return "*" * (len(digits) - 4) + digits[-4:]


def mask_sensitive_data(text: str) -> str:
    """Mask email addresses and phone numbers inside a paragraph."""
    masked = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", mask_email, text)
    masked = re.sub(r"\b\d{10}\b", mask_phone, masked)
    return masked


def audit_password(password: str) -> tuple[int, dict[str, bool], str]:
    """Evaluate password against 5 security rules and assign a score out of 5."""
    has_length = len(password) >= 10
    has_mixed_case = any(ch.isupper() for ch in password) and any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(not ch.isalnum() and not ch.isspace() for ch in password)
    no_spaces = not any(ch.isspace() for ch in password)

    rules = {
        "Minimum length >= 10 characters": has_length,
        "Mixed case (uppercase & lowercase)": has_mixed_case,
        "Contains at least one digit": has_digit,
        "Contains at least one special symbol": has_symbol,
        "Contains no whitespace": no_spaces,
    }

    score = sum(rules.values())
    if score == 5:
        label = "Very Strong"
    elif score == 4:
        label = "Strong"
    elif score == 3:
        label = "Moderate"
    elif score == 2:
        label = "Weak"
    else:
        label = "Very Weak"

    return score, rules, label


def print_report(stats: dict, pw_result: tuple[int, dict[str, bool], str]) -> None:
    """Print the formatted Text Forensics and Password Policy Audit report."""
    score, rules, label = pw_result

    print("\n" + "=" * 60)
    print("         TEXT FORENSICS REPORT")
    print("=" * 60)
    print(f"Total Characters      : {stats['total_chars']}")
    print(f"Word Count            : {stats['word_count']}")
    print(f"Sentence Count        : {stats['sentence_count']}")
    print("\nCharacter Breakdown:")
    print(f"  - Uppercase letters : {stats['uppercase']}")
    print(f"  - Lowercase letters : {stats['lowercase']}")
    print(f"  - Digits            : {stats['digits']}")
    print(f"  - Spaces/Whitespace : {stats['spaces']}")
    print(f"  - Special symbols   : {stats['special']}")

    pal_str = ", ".join(stats["palindromes"]) if stats["palindromes"] else "None found"
    print(f"\nPalindrome Words      : {pal_str}")
    print(f"Reversed Words        : {stats['reversed_preview']}")
    print(f"Masked Preview        : {stats['masked_preview']}")

    print("\n" + "=" * 60)
    print("         PASSWORD POLICY AUDIT REPORT")
    print("=" * 60)
    for rule_name, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {rule_name}")
    print("-" * 60)
    print(f"Strength Score        : {score} / 5 ({label})")
    print("=" * 60)


def main() -> None:
    """Accept paragraph and candidate password, then generate audit report."""
    print("TEXT FORENSICS & PASSWORD POLICY AUDITOR (Q1.2)")
    paragraph = input("Enter a multi-word paragraph: ")
    if not paragraph.strip():
        print("Empty paragraph entered. Exiting.")
        return

    password = input("Enter a candidate password to audit: ")
    stats = analyze_paragraph(paragraph)
    pw_result = audit_password(password)
    print_report(stats, pw_result)


if __name__ == "__main__":
    main()
