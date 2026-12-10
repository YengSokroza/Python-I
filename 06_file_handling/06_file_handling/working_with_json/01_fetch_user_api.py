import requests

# API Endpoint
url = "https://jsonplaceholder.typicode.com/users/2"

# Make the request
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:

    # Parse JSON response
    data = response.json()

    print(type(data))

    # Access and print data
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])

else:
    print("Error fetching data. Status code:", response.status_code)

    