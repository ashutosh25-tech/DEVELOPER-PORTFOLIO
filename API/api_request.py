import urllib.request
import json

# Public API URL
url = "https://jsonplaceholder.typicode.com/posts/1"

# Fetch API data
response = urllib.request.urlopen(url)

# Read JSON response
data = json.loads(response.read().decode())

# Display API response
print("API RESPONSE")
print("====================")
print(json.dumps(data, indent=4))

# Save response in JSON file
with open("response.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nAPI data saved successfully!")
