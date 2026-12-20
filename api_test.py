import requests

response = requests.get("https://api.github.com/users/Murugan2004-ds")
print(response.status_code)

data = response.json()
print(data["login"])
print(data["public_repos"])
print(data["followers"])
print(data["created_at"])