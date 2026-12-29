import requests
import time
from requests.exceptions import Timeout, ConnectionError, HTTPError, JSONDecodeError

def safe_fetch(url):

    attempts = 3

    while attempts > 0:

        try:
            print("Fetching data...")

            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()

            return data


        except Timeout:
            print("Error: Request timeout")

        except ConnectionError:
            print("Error: Connection failed")

        except HTTPError:
            print("Error: HTTP status error")

        except JSONDecodeError:
            print("Error: Invalid JSON data")


        attempts = attempts - 1

        if attempts > 0:
            print("Retrying...")
            time.sleep(1)

    return {
        "status": "fallback",
        "data": None
    }


api_url = "https://official-joke-api.appspot.com/jokes/random"

result = safe_fetch(api_url)

print("\nResult:")
print(result)
