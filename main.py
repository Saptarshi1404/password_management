import os
import json
import base64
import getpass
import secrets

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

#project settings
VAULT_FILE = "vault.json"
ITERATIONS = 600000
MAX_ATTEMPTS = 3

def generate_key(master_password, salt):

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )

    key = base64.urlsafe_b64encode(
        kdf.derive(master_password.encode())
    )

    return key
def encrypt_data(data, cipher):

    json_data = json.dumps(data)

    encrypted_data = cipher.encrypt(
        json_data.encode()
    )

    return encrypted_data
def decrypt_data(encrypted_data, cipher):

    decrypted_data = cipher.decrypt(
        encrypted_data
    )

    data = json.loads(
        decrypted_data.decode()
    )

    return data
def create_vault(master_password):

    salt = secrets.token_bytes(16)

    key = generate_key(master_password, salt)

    cipher = Fernet(key)

    encrypted_data = encrypt_data({}, cipher)

    vault = {
        "salt": base64.b64encode(salt).decode(),
        "data": encrypted_data.decode()
    }

    try:
        with open(VAULT_FILE, "w") as file:
            json.dump(vault, file)

        print("Vault created successfully!")

    except OSError:
        print("Error: Unable to create vault file.")
        return False

    return True
def load_vault(master_password):

    try:
        with open(VAULT_FILE, "r") as file:
            vault = json.load(file)

        salt = base64.b64decode(vault["salt"], validate=True)

        if len(salt) != 16:
            raise ValueError("Invalid salt")

        key = generate_key(master_password, salt)

        cipher = Fernet(key)

        data = decrypt_data(
            vault["data"].encode(),
            cipher
        )

        return cipher, data

    except InvalidToken:
        print("Wrong master password!")
        return None, None

    except (OSError, json.JSONDecodeError, KeyError,
            ValueError, TypeError, UnicodeDecodeError):
        print("Error: Vault file is damaged or inaccessible.")
        return None, None
def authenticate():

    
    if not os.path.exists(VAULT_FILE):

        print("\nCreate your master password.")

        password = getpass.getpass("New master password: ")
        confirm = getpass.getpass("Confirm master password: ")

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return None, None

        if password != confirm:
            print("Passwords do not match!")
            return None, None

        if create_vault(password):
            return load_vault(password)

        return None, None

    else:

        for attempt in range(MAX_ATTEMPTS):

            password = getpass.getpass("Enter master password: ")

            cipher, data = load_vault(password)

            if cipher is not None:
                print("\nLogin successful!")
                return cipher, data

            print(f"Attempts remaining: {MAX_ATTEMPTS - attempt - 1}")

        print("Maximum attempts reached. Access denied.")

        return None, None
def save_vault(cipher, data):

    try:
        encrypted_data = encrypt_data(data, cipher)

        with open(VAULT_FILE, "r") as file:
            vault = json.load(file)

        vault["data"] = encrypted_data.decode()

        with open(VAULT_FILE, "w") as file:
            json.dump(vault, file)

        print("Vault saved successfully!")

    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        print("Error: Unable to save vault.")
def add_password(data):

    website = input("Enter website name: ")
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    if not website or not username or not password:
        print("All fields are required!")
        return

    data[website] = {
        "username": username,
        "password": password
    }

    print("Password added successfully!")
def retrieve_password(data):

    website = input("Enter website name: ")

    if website in data:

        print("\nPassword Details")
        print("----------------------")
        print("Website:", website)
        print("Username:", data[website]["username"])
        print("Password:", data[website]["password"])

    else:
        print("No password found for this website.")
def main():

    print("\n================================")
    print("     COMMAND LINE PASSWORD MANAGER")
    print("================================")

    cipher, data = authenticate()

    if cipher is None:
        return

    while True:

        print("\n1. Add Password")
        print("2. Retrieve Password")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_password(data)
            save_vault(cipher, data)

        elif choice == "2":

            retrieve_password(data)

        elif choice == "3":

            print("Thank you for using Password Manager!")
            break

        else:

            print("Invalid choice! Try again.")
def main():

    print("\n================================")
    print("     COMMAND LINE PASSWORD MANAGER")
    print("================================")

    cipher, data = authenticate()

    if cipher is None:
        return

    while True:

        print("\n1. Add Password")
        print("2. Retrieve Password")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_password(data)
            save_vault(cipher, data)

        elif choice == "2":

            retrieve_password(data)

        elif choice == "3":

            print("Thank you for using Password Manager!")
            break

        else:

            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()                                    