import requests

# 1. Define the variable by making the request
response = requests.get('https://api.github.com')

# 2. Now you can safely use it
print(response.status_code)

