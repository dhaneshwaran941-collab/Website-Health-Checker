
import requests
import time
import sys

def check_website(url):
    try:
        start_time = time.time()

        response = requests.get(url, timeout=5)

        end_time = time.time()
        response_time = (end_time - start_time) * 1000

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        return status, response.status_code, response_time

    except requests.exceptions.RequestException:
        return "DOWN", "ERROR", 0


def main():
    with open("sites.txt", "r") as file:
        websites = [line.strip() for line in file if line.strip()]

    print("\n" + "=" * 75)
    print("                 WEBSITE HEALTH CHECKER")
    print("=" * 75)

    print(f"{'WEBSITE':<40} {'STATUS':<10} {'CODE':<10} {'TIME (ms)':<12}")
    print("-" * 75)

    any_down = False

    for url in websites:
        status, code, response_time = check_website(url)

        print(f"{url:<40} {status:<10} {str(code):<10} {response_time:.2f}")

        if status == "DOWN":
            any_down = True

    print("=" * 75)

    if any_down:
        print("Result: Some websites are DOWN.")
        sys.exit(1)
    else:
        print("Result: All websites are UP!")
        sys.exit(0)


if __name__ == "__main__":
    main()
