import hashlib
import requests

def check_pwned_api(password: str) -> int:
    """Checks HIBP API using k-Anonymity. Returns breach count."""
    sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1_hash[:5], sha1_hash[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url, timeout=5)

    if response.status_code != 200:
        return 0

    hashes = (line.split(":") for line in response.text.splitlines())
    for target_suffix, count in hashes:
        if target_suffix == suffix:
            return int(count)
    return 0