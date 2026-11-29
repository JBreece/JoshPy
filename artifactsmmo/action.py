from settings import API_TOKEN, CHARACTERS
import requests, update, json

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

update.update_characters()

def take_action(act, payload):
    url = f"https://api.artifactsmmo.com/my/{CHARACTER_NAME}/action/{act}"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }

    # "payload" arg should be whatever optional fields are required for this action
    # body = { "code": "wooden_staff" }
    body = {}
    if(payload):
        try:
            body = json.loads(payload)
        except json.JSONDecodeError:
            print("Invalid JSON format. Ensure keys and strings use double quotes.")

    try:
        response = requests.post(url, headers=headers, json=body)
        data = response.json()
        
        if "error" in data:
            raise Exception(data["error"]["message"])
            
        details = data["data"]["details"]
        print(f"Action {act} taken successfully!")
        print(f"🌟 {details['xp']} XP gained.")
    except Exception as e:
        print(f"❌ {e}")

if __name__ == "__main__":
    act = input("What action should be taken?")
    payload = input("What (optional) payload do you need to send?")
    take_action(act, payload)
