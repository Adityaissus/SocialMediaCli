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
    def __init__(self, username, password):
        self.data=load_data()
        
    
    def new_account(self,username,password):
        data = load_data()  
        if self.username in data:
            print ("This Username Already Exists.")
            return
        hashed = hashlib.sha256(password.encode()).hexdigest()
        self.data["users"][username]={
            "password":hashed,
            "username":username,
            "post":[],
            "following":[]
        }
    
if __name__ == "__main__":
    print("1. Create new user")
    print()
    a = int(input("Enter a choice: "))
    if a == 1:
        username = input("Enter username: ")
        password = input("Enter password: ")
        social = SocialMedia(username, password)
        print(social.new_account())
