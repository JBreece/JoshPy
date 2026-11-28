from settings import API_TOKEN, CHARACTERS
import requests

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

# Unequip the item in the weapon slot — moves it back to your inventory
url = f"https://api.artifactsmmo.com/my/{CHARACTER_NAME}/action/unequip"
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

# The payload is a list of slots to unequip.
# "quantity" is optional and only applies to utility slots.
body = [{ "slot": "weapon" }]

try:
    response = requests.post(url, headers=headers, json=body)
    data = response.json()
    
    if "error" in data:
        raise Exception(data["error"]["message"])
        
    character = data["data"]["character"]
    print(f"🎒 Unequipped weapon! It is now in your inventory.")
    print(f"📦 Inventory capacity: {len(character['inventory'])} / {character['inventory_max_items']}")
except Exception as e:
    print(f"❌ {e}")