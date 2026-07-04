import requests

auth_url = "https://geotek.pro/api/Token"

credentials = {
    "userName": "azlog",
    "password": "Azlogistics2025!"
}

get_token_response = requests.post(auth_url, json=credentials)

if get_token_response.status_code == 200:
    token = get_token_response.json().get("token")
    print(f"Token {token} has been get")
else:
    print(f"Authorization Error ({get_token_response.status_code}): {get_token_response.text}")

trackin_url = "https://geotek.pro/api/docs/index.html"

headers = {
    "Authorization": f"Bearer {token}"
}

data_response = requests(trackin_url, headers=headers)

if data_response.status_code == 401:
    print("Error 401: Please check API key")

else:
    print(data_response.json())