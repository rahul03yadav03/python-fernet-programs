#import fernet class from cryptography library
from cryptography.fernet import Fernet


#Generate key
key = Fernet.generate_key()

#create fernet object using the key
f = Fernet(key)


# Take message input
message = input("Please enter a message: ")


# Convert to bytes
e_message = message.encode()


# Encrypt message
encr = f.encrypt(e_message)


# Decrypt message
decr = f.decrypt(encr)


# Convert decrypted bytes back to string
d_decr = decr.decode()


# Print results
print("Here is encrypted message: ",encr)
print("Here is decrypted message: ",d_decr)
