# Import Fernet class from cryptography library
from cryptography.fernet import Fernet


# Generate a new secret encryption key
key = Fernet.generate_key()


# Convert the key from bytes to readable string format
d_key = key.decode()


# Print the generated key
print("Here is a generated key: ",d_key)
