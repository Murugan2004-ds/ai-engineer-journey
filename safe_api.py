import requests

def get_user(username):
    url = "https://api.github.com/users/" + username
    try:
        response = requests.get(url,timeout=5)
    except requests.exceptions.RequestException :
        return None

    if response.status_code !=200:
        return None
    return response.json()


names =["Murugan2004-ds","torvalds","fake-user-xyz-123"] 

for name in names:
    user_data = get_user(name)
    if user_data:
        print(user_data["login"],user_data["public_repos"])
    else:
        print("Could not get user data for:", name)

