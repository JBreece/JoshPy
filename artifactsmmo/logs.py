from settings import API_TOKEN, CHARACTERS
import requests

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

url = f"https://api.artifactsmmo.com/my/logs/{CHARACTER_NAME}" # Remove character name from URL to get all characters
headers = {
  "Accept": "application/json",
  "Authorization": f"Bearer {TOKEN}"
}

response = requests.get(url, params={"page": 1, "size": 50}, headers=headers)
print(response.json())