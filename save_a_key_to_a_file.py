#import fernet class from cryptograhy library
from cryptography.fernet import Fernet


#generate a new secret key
key = Fernet.generate_key()


# Save the key to a file
with open("key.key", "wb") as fi:

    # write the key bytes to file
    stored_key = fi.write(key)

# Inform the user, that key has benn saved
print("Key has been saved")
