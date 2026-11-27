
#Requires requests; install with: pip install requests

import requests

def fetch_status(url: str) -> int:
    """Fetch a URL with a timeout and return its HTTP status code."""
    response = requests.get(url, timeout=10)
    return response.status_code

def main() -> None:
    target_url = "https://httpbin.org/get"
    status_code = fetch_status(target_url)
    print(f"URL: {target_url}")
    print(f"HTTP Status Code: {status_code}")

if __name__ == "__main__":
    main()