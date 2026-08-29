import argparse
import json
from src.analyzer import evaluate_password
from src.breach_checker import check_pwned_api
from src.generator import generate_strong_password

def main():
    parser = argparse.ArgumentParser(description="Password Strength & Risk Engine")
    parser.add_argument("-p", "--password", help="Password to evaluate", required=True)
    args = parser.parse_args()

    result = evaluate_password(args.password)
    result["pwned_count"] = check_pwned_api(args.password)
    
    if result["strength"] != "Strong" or result["pwned_count"] > 0:
        result["suggested_alternative"] = generate_strong_password()

    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()