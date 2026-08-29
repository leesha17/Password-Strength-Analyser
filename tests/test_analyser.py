from src.analyzer import calculate_entropy, evaluate_password

def test_weak_password():
    res = evaluate_password("12345")
    assert res["strength"] == "Weak"

def test_strong_password():
    res = evaluate_password("K#9mQ2$xP9!vL7&w")
    assert res["strength"] == "Strong"

def test_entropy_calculation():
    # Length 8, pool size 10 (digits only) -> 8 * log2(10) ~ 26.57 bits
    entropy = calculate_entropy("12345678")
    assert 26.0 <= entropy <= 27.0