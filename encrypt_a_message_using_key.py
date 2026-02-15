#import fernet class from cryptography library
from cryptography.fernet import Fernet


#generate a new secret encryption key
key = Fernet.generate_key()


#create fernet object using the key
f = Fernet(key)


#take message from user
message = input("Enter your message: ")

#converet message to bytes
e_message = message.encode()

#encrypt the message
encry = f.encrypt(e_message)


#convert encrypted message to readable string
d_decrypt = encry.decode()


# Print encrypted message
print("Here is your Encrypted message: ",d_decrypt)


