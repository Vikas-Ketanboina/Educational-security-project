from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
LOG_FILE = "encrypted_logs.enc"

# Load the encryption key
with open(KEY_FILE, "rb") as f:
    key = f.read()

cipher = Fernet(key)

print("Decrypted keystrokes:\n")

# Read and decrypt logs
with open(LOG_FILE, "rb") as f:
    for line in f:
        decrypted = cipher.decrypt(line.strip())
        print(decrypted.decode(), end="")
