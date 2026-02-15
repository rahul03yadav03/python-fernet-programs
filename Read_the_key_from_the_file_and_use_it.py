#import fernet class from cryptography library
from cryptography.fernet import Fernet


# Read the key from file
with open("key.key", "rb") as fi:
    n_key = fi.read()


# Create Fernet object using the saved key
f = Fernet(n_key)


# Take user message
message = input("Enter any message: ")


# Convert message to bytes
d_message = message.encode()


# Encrypt the message using Fernet object
encry = f.encrypt(d_message)


# Decrypt the message using Fernet object
decry = f.decrypt(encry)


# Convert decrypted bytes back to string
d_decry = decry.decode()


# Print results
print("Here is your encrypted message: ",encry)
print("Here is your decrypted message: ",d_decry)
