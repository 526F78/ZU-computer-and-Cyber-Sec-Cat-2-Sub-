import hashlib
import re


# We start with the Password Security Class

class PasswordSecurity:

    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def check_strength(self, password):
        """Validate password strength"""
        if len(password) < 8:
            print("Password must be at least 8 characters long.")
            return False
        if not re.search(r"[A-Z]", password):
            print("Password must contain at least one uppercase letter.")
            return False
        if not re.search(r"[a-z]", password):
            print("Password must contain at least one lowercase letter.")
            return False
        if not re.search(r"[0-9]", password):
            print("Password must contain at least one number.")
            return False

        print("Password is strong.")
        return True

# This is the User Class

class User:

    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password


# Authentication System Class

class AuthenticationSystem:

    def __init__(self):
        self.users = {}  # Secure storage (dictionary)

    def register(self, username, password):
        security = PasswordSecurity()

        if username in self.users:
            print("Username already exists.")
            return

        if security.check_strength(password):
            hashed = security.hash_password(password)
            self.users[username] = User(username, hashed)
            print("User registered successfully.")

    def login(self, username, password):
        security = PasswordSecurity()

        if username not in self.users:
            print("Access denied: User not found.")
            return False

        hashed_input = security.hash_password(password)

        if hashed_input == self.users[username].hashed_password:
            print("Authentication successful. Access granted.")
            return True
        else:
            print("Authentication failed. Incorrect password.")
            return False


# Program Execution

auth_system = AuthenticationSystem()

# Register user
username = input("Enter username: ")
password = input("Enter password: ")
auth_system.register(username, password)

# Login attempt
print("\n--- Login ---")
login_user = input("Enter username: ")
login_pass = input("Enter password: ")


result = auth_system.login(login_user, login_pass)
#This gives you a reply to your login attempt

if result:
    print("Welcome to the secure system.")
else:
    print("Access denied.")

#It closses the powershell

input("\nPress Enter to exit...")