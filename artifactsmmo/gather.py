from settings import API_TOKEN, CHARACTERS
import requests

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

# Gather the resource on the current tile (Ash Tree at -1,0)
url = f"https://api.artifactsmmo.com/my/{CHARACTER_NAME}/action/gathering"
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
        
    details = data["data"]["details"]
    drops_str = ", ".join([f"{i['quantity']}x {i['code']}" for i in details["items"]])
    
    print(f"🪓 Gathered successfully! Gained: {drops_str}")
    print(f"🌟 {details['xp']} Woodcutting XP gained.")
except Exception as e:
    print(f"❌ {e}")