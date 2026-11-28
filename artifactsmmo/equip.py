from settings import API_TOKEN, CHARACTERS
import requests

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

# Equip the wooden staff from your inventory into the weapon slot
url = f"https://api.artifactsmmo.com/my/{CHARACTER_NAME}/action/equip"
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

# The payload is a list of items to equip.
# "quantity" is optional and only applies to utilities.
body = [{ "code": "wooden_staff", "slot": "weapon" }]

try:
    response = requests.post(url, headers=headers, json=body)
    data = response.json()
    
    if "error" in data:
        raise Exception(data["error"]["message"])
        
    char = data["data"]["character"]
    print(f"✅ Equipped wooden_staff in weapon slot!")
    print(f"⚔️  Your earth attack is now {char['attack_earth']}")
except Exception as e:
    print(f"❌ {e}")