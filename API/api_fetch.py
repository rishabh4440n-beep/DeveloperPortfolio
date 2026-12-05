import requests
import json

# We are using a free fake API for testing
url = "https://jsonplaceholder.typicode.com/users"

print("Fetching data from API...")

try:
    # Sending GET request
    response = requests.get(url)
    
    # Checking if request was successful
    if response.status_code == 200:
        data = response.json()
        
        # Saving the data to a JSON file in the same folder
        with open("API/api_response.json", "w") as file:
            json.dump(data, file, indent=4)
            
        print("Success! Data saved to API/api_response.json")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")

except Exception as e:
    print(f"An error occurred: {e}")