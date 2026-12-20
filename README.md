# 🔐 Command Line Password Manager

A Python-based Command Line Password Manager that allows users to securely store and retrieve their website login credentials using master-password authentication and encryption.

## 📌 Project Overview

The Command Line Password Manager is a simple Python application designed to manage website usernames and passwords in one place.

It uses a master password to authenticate users and Fernet encryption to protect stored credentials. The encrypted data is saved locally in a JSON file.

## ✨ Features

- **Master Password Authentication:** Create and use a master password to access the password vault.
- **Password Encryption:** Uses Fernet symmetric encryption to protect stored credentials.
- **Secure Key Derivation:** Uses PBKDF2HMAC with SHA-256 to generate an encryption key.
- **Add Password:** Store website names, usernames, and passwords.
- **Retrieve Password:** Retrieve saved login credentials using the website name.
- **Limited Login Attempts:** Allows a maximum of three login attempts.
- **Local Storage:** Stores encrypted information in a local JSON file.
- **Input Validation:** Checks required fields before saving credentials.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Encryption Library:** Cryptography
- **Data Storage:** JSON
- **Key Derivation:** PBKDF2HMAC
- **Hashing Algorithm:** SHA-256

## 📂 Project Structure

```text
password_management/
│
├── main.py
├── requirements.txt
├── README.md
└── vault.json (created automatically)
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Saptarshi1404/password_management.git
```

### 2. Navigate to the Project Directory

```bash
cd password_management
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

## 📖 How to Use

1. Run the Python program.
2. On the first run, create a master password.
3. Confirm your master password.
4. After successful authentication, the main menu appears.
5. Select an option according to your requirement.

### Main Menu

```text
================================
    COMMAND LINE PASSWORD MANAGER
================================

1. Add Password
2. Retrieve Password
3. Exit

Enter your choice:
```

### Available Operations

**1. Add Password**
- Enter the website name.
- Enter the username.
- Enter the password.
- The credentials are encrypted and saved.

**2. Retrieve Password**
- Enter the website name.
- The application displays the corresponding saved username and password.

**3. Exit**
- Exit the application.

## 🔒 Security Implementation

The project uses the following security techniques:

- Fernet encryption for protecting stored credentials.
- PBKDF2HMAC for deriving the encryption key from the master password.
- SHA-256 as the underlying hash algorithm.
- A randomly generated salt for key derivation.
- A limited number of authentication attempts.

**Note:** This is an educational project and has not undergone a professional security audit. It should not be relied upon as a production password manager.

## 🎯 Project Objectives

- To understand Python file handling.
- To learn JSON data storage.
- To understand encryption and decryption.
- To implement password-based authentication.
- To develop a practical command-line application.

## 👨‍💻 Author

Developed as a Python programming project.

## 📜 License

This project is intended for educational purposes.
