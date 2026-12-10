# Fetch API data and display it in a readable JSON format

import requests
import json

# API Endpoint
url = "https://jsonplaceholder.typicode.com/users"

# Make the request
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:

    # Parse JSON response
    # response.json() - Converts API JSON into Python data
    data = response.json()

    # Display data in a readable JSON format
    print(json.dumps(data, indent=4))

else:
    print("Error fetching data. Status code:", response.status_code)