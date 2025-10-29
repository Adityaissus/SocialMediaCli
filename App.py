import json
import hashlib

# File to store user data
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
    def __init__(self):
        self.data = load_data()
        self.current_user = None  # Keeps track of logged-in user

    def new_account(self, username, password):
        """Create a new user account."""
        if "users" not in self.data:
            self.data["users"] = {}

        if username in self.data["users"]:
            return "This username already exists."

        hashed = hashlib.sha256(password.encode()).hexdigest()
        self.data["users"][username] = {
            "password": hashed,
            "bio": "",
            "posts": [],
            "following": []
        }

        save_data(self.data)
        return f"Account created successfully for {username}!"

    def login(self, username, password):
        """Login an existing user."""
        if "users" not in self.data or username not in self.data["users"]:
            return "User not found."

        hashed = hashlib.sha256(password.encode()).hexdigest()
        if hashed == self.data["users"][username]["password"]:
            self.current_user = username
            return f"Login successful! Welcome, {username}."
        else:
            return "Incorrect password."

    def bio_account(self, bio):
        """Update the bio of the logged-in user."""
        if not self.current_user:
            return "Please log in first."
        self.data["users"][self.current_user]["bio"] = bio
        save_data(self.data)
        return f"Bio updated successfully for {self.current_user}!"

    def add_new_post(self, post):
        """Add a new post for the logged-in user."""
        if not self.current_user:
            return "Please log in first."
        self.data["users"][self.current_user]["posts"].append(post)
        save_data(self.data)
        return "Post added successfully!"

    def view_profile(self):
        """View the current user's profile details."""
        if not self.current_user:
            return "Please log in first."
        user = self.data["users"][self.current_user]
        posts = "\n  - " + "\n  - ".join(user["posts"]) if user["posts"] else "No posts yet."
        return f"""
Username: {self.current_user}
Bio: {user['bio'] or 'No bio yet.'}
Posts: {posts}
"""

    def view_all_users(self):
        """View all registered users."""
        if not self.current_user:
            return "Please log in first."
        if "users" not in self.data or not self.data["users"]:
            return "No users found."
        all_users = list(self.data["users"].keys())
        return "Registered Users:\n" + "\n".join(f"- {u}" for u in all_users)

    def delete_user(self):
        """Delete the logged-in user's account."""
        if not self.current_user:
            return "Please log in first."
        username = self.current_user
        self.data["users"].pop(username, None)
        save_data(self.data)
        self.current_user = None
        return f"User '{username}' has been deleted successfully."

    def logout(self):
        """Logout the current user."""
        if not self.current_user:
            return "No user is currently logged in."
        user = self.current_user
        self.current_user = None
        return f"User '{user}' logged out successfully!"


# ------------------ MAIN APP LOOP ------------------
if __name__ == "__main__":
    app = SocialMedia()

    while True:
        print("\n==== Simple Social Media App ====")
        print("1. Create new user")
        print("2. Login")
        print("3. Update Bio")
        print("4. Add a Post")
        print("5. View Profile")
        print("6. View All Users")
        print("7. Delete User")
        print("8. Logout")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(app.new_account(username, password))

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(app.login(username, password))

        elif choice == "3":
            bio = input("Enter your new bio: ")
            print(app.bio_account(bio))

        elif choice == "4":
            post = input("Write something to post: ")
            print(app.add_new_post(post))

        elif choice == "5":
            print(app.view_profile())

        elif choice == "6":
            print(app.view_all_users())

        elif choice == "7":
            print(app.delete_user())

        elif choice == "8":
            print(app.logout())

        elif choice == "9":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
