import json
import os

def get_chatbot_response(user_input):
    remedies_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'remedies', 'remedies.json')
    try:
        with open(remedies_path, 'r') as f:
            remedies = json.load(f)
    except Exception:
        remedies = {}

    user_input_lower = user_input.lower()
    for key in remedies:
        if key in user_input_lower:
            return remedies[key]
    return "Sorry, I don't have a remedy for that. Please ask about cavity, gum disease, or toothache."