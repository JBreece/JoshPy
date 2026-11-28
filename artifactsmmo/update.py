from settings import API_TOKEN, ACCOUNT_NAME
import requests, json, os, shutil

TOKEN = API_TOKEN
ACCOUNT = ACCOUNT_NAME

def update_characters():
    url = f"https://api.artifactsmmo.com/accounts/{ACCOUNT}/characters"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }

    try:
        # Retrieve character data from Artifacts API
        response = requests.get(url, headers=headers)
        data = response.json()
        if "error" in data:
            raise Exception(data["error"]["message"])

        character_data = data.get("data")

        # Read and backup config
        with open("config.json", "r", encoding="utf-8") as file:
            config = json.load(file)
            shutil.copy2("config.json", "config.bak.json")

        # Update character data (write to config)
        with open("config.tmp", "w", encoding="utf-8") as file:
            for i in range(len(character_data)):
                char_name = character_data[i]['name']
                if char_name not in config["characters"]:
                    config["characters"].append(char_name)
            json.dump(config, file, indent=4)
        os.replace("config.tmp", "config.json")
        return True
            
    except Exception as e:
        print(f"❌ {e}")
        return False

if __name__ == "__main__":
    if(update_characters()):
        print("Updated character data successfully.")
    else:
        print("Failed to update character data.")