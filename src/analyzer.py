import math
import re

def calculate_entropy(password: str) -> float:
    """Calculates password entropy in bits."""
    pool_size = 0
    if re.search(r"[a-z]", password): pool_size += 26
    if re.search(r"[A-Z]", password): pool_size += 26
    if re.search(r"\d", password): pool_size += 10
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\",./<>?]", password): pool_size += 32

    if pool_size == 0 or len(password) == 0:
        return 0.0

    return len(password) * math.log2(pool_size)

def evaluate_password(password: str) -> dict:
    length = len(password)
    entropy = calculate_entropy(password)

    # Basic Checks
    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[!@#$%^&*()_+\-=\[\]{};':\",./<>?]", password))

    # Strength Categorization
    if entropy < 40 or length < 8:
        strength = "Weak"
    elif entropy < 60 or not (has_upper and has_lower and (has_digit or has_special)):
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "length": length,
        "entropy_bits": round(entropy, 2),
        "strength": strength,
        "checks": {
            "has_uppercase": has_upper,
            "has_lowercase": has_lower,
            "has_digits": has_digit,
            "has_special": has_special,
        }
    }