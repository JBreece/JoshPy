from settings import API_TOKEN, CHARACTERS
import requests

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

# API endpoint to make your character rest and recover HP
url = f"https://api.artifactsmmo.com/my/{CHARACTER_NAME}/action/rest"
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

try:
    response = requests.post(url, headers=headers)
    data = response.json()
    
    if "error" in data:
        raise Exception(data["error"]["message"])
        
    hp_restored = data["data"]["hp_restored"]
    character = data["data"]["character"]
    
    print(f"🛏️  Rested and restored {hp_restored} HP.")
    print(f"❤️  Current HP: {character['hp']}/{character['max_hp']}")
except Exception as e:
    print(f"❌ {e}")