# DEPRECATED - Note, this whole thing can be replaced with just the __main__ function implemented in action.py.
# That's the whole purpose of a __main__ function - to be able to run the script standalone.

from settings import API_TOKEN, CHARACTERS
import action

TOKEN = API_TOKEN
CHARACTER_NAME = CHARACTERS[0]

act = input("What action should be taken?")
payload = input("What (optional) payload do you need to send?")

action.take_action(act, payload)