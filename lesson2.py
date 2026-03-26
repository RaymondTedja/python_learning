import requests

# This is exactly like fetch() in JS
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

# Convert response to dict (like JSON.parse() in JS)
data = response.json()

print(data)
print(data["title"])
print(data["completed"])