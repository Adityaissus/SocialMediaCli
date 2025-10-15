import json
import hashlib
Social_Media_file = "social_media.json"

def save_data(data):
    """Save data to JSON file."""
    with open(Social_Media_file, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    """Load data from JSON file and return it."""
    try:
        with open(Social_Media_file, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}  
    return data
    
class SocialMedia:
    def __init__(self,username,password):
        self.username=username
        self.password=password

    def new_account(self):
        if self.username in save_data:
            return "This Username Already Exists"
        elif self.username!=save_data["username"]:
            return f"WELCOME{self.username}"


