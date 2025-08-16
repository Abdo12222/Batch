from Crypto.Cipher import AES
import base64
import secrets

# make a random AES key (store this securely)
EKEY = secrets.token_bytes(16)  # 16 bytes = 128-bit key

#pad password to be a multiple of 16 bytes 
def pad(text):
    return text + (16 - len(text) % 16) * chr(16 - len(text) % 16)

# encrypt password
def encrypt_password(password, key):
    cipher = AES.new(key, AES.MODE_ECB)  # Using ECB mode (consider CBC with IV for better security)
    PadedPaswrd = pad(password)
    encryptedByts = cipher.encrypt(PadedPaswrd.encode())
    return base64.b64encode(encryptedByts).decode()

#  user input
domain = input("Enter the domain: ").strip()
username = input("Enter the username: ").strip()
password = input("Enter your password: ").strip()

# Encrypt password
EncryptedPaswrd = encrypt_password(password, EKEY)

# Store the passwords in a file
with open("passwords.txt", "a") as file:
    file.write(f"{domain}:{username}:{EncryptedPaswrd}\n")

# Save AES key (further improvment to secure it's storage)
with open("aes_key.txt", "wb") as key_file:
    key_file.write(EKEY)

print("Password stored")