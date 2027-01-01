import json
import os
import sys
import time
from datetime import UTC, datetime

import requests

TIMEOUT = float(os.getenv("TIMEOUT", "5"))
SITES_FILE = os.getenv("SITES_FILE", "sites.txt")
RESULTS_FILE = os.getenv("RESULTS_FILE", "results/history.json")


def check_site(url, timeout=TIMEOUT):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=timeout)
        response_time = (time.time() - start_time) * 1000

        return {
            "url": url,
            "status": "UP" if response.status_code < 400 else "DOWN",
            "status_code": response.status_code,
            "response_time_ms": round(response_time, 2)
        }

    except requests.exceptions.RequestException:
        return {
            "url": url,
            "status": "DOWN",
            "status_code": "ERROR",
            "response_time_ms": None
        }


def load_sites(path=SITES_FILE):
    with open(path, "r") as file:
        return [line.strip() for line in file if line.strip()]


def save_history(results, path=RESULTS_FILE):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    history = []

    if os.path.exists(path):
        try:
            with open(path, "r") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []

    for result in results:
        history.append({
            "timestamp": datetime.now(UTC).isoformat(),
            **result
        })

    with open(path, "w") as file:
        json.dump(history, file, indent=4)


def main():
    try:
        websites = load_sites()
    except OSError:
        print(f"Error: Cannot open {SITES_FILE}")
        sys.exit(1)

    if not websites:
        print("No websites found.")
        sys.exit(1)

    print("\n" + "=" * 75)
    print("UPTIMEWATCH - WEBSITE HEALTH CHECKER")
    print("=" * 75)

    results = []

    for url in websites:
        result = check_site(url)
        results.append(result)

        print(
            f"{url:<40} {result['status']:<10} "
            f"{result['status_code']!s:<10} "
            f"{result['response_time_ms']!s:<12}"
        )

    save_history(results)

    print("=" * 75)
    print(f"History saved to: {RESULTS_FILE}")

    if any(result["status"] == "DOWN" for result in results):
        print("Result: Some websites are DOWN.")
        sys.exit(1)

    print("Result: All websites are UP!")
    sys.exit(0)


if __name__ == "__main__":
    main()