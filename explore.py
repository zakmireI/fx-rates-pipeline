import json
import requests

URL = "https://api.frankfurter.dev/v2/rates"
params = {
    "base": "GBP",
    "quotes": "EUR,USD",
    "from": "2026-12-14",
    "to": "2026-12-21",
}

# timeout: without it, a stuck API could freeze the pipeline
response = requests.get(URL, params=params, timeout=10)

# stop with a clear error if the API returns 4xx or 5xx
response.raise_for_status()

print(json.dumps(response.json(), indent=2))