# fetch_data.py
"""
Fetch raw data from API
"""

import requests

def fetch_data(config):
    """
    Fetch data from API using settings from config.
    Returns raw JSON data as a Python dictionary.
    """

    endpoint = config["api"]["endpoint"]
    api_key = config["api"]["api_key"]
    timeout = config["api"]["timeout"]

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.get(endpoint, headers=headers, timeout=timeout)
        response.raise_for_status()  # raise error if status not 200
        data = response.json()       # parse JSON response

        if config["flags"]["verbose"]:
            print(f"Fetched {len(data)} records from API.")

        return data

    except requests.exceptions.RequestException as e:
        print("Error fetching data from API.")
        print(f"Details: {e}")
        return {}  # return empty dict on failure
