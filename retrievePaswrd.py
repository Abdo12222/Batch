from Crypto.Cipher import AES
import base64

# Function to unpad decrypted text
def unpad(text):
    return text[:-ord(text[-1])]

# Function to decrypt password
def DecryptedPaswrd(EncryptedPaswrd, key):
    cipher = AES.new(key, AES.MODE_ECB)
    decryptedByts = cipher.decrypt(base64.b64decode(EncryptedPaswrd))
    return unpad(decryptedByts.decode())

# Load AES key (This should be stored securely in a real system)
with open("aes_key.txt", "rb") as key_file:
    EKEY = key_file.read()

# Get domain from user
domain_to_find = input("Enter the domain to retrieve the password: ").strip()

# Search for the domain in file
ISfound = False
with open("passwords.txt", "r") as file:
    for line in file:
        domain, username, EncryptedPaswrd = line.strip().split(":")
        if domain == domain_to_find:
            DecryptedPaswrd = DecryptedPaswrd(EncryptedPaswrd, EKEY)
            print(f"Username: {username}")
            print(f"Password: {DecryptedPaswrd}")
            found = True
            break

if not found:
    print("No password found for the given domain.")
