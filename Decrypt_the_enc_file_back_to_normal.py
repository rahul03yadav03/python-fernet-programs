# Import Fernet class from cryptography library
from cryptography.fernet import Fernet

# Read the saved key
with open("ke.ke", "rb") as fi:
    red = fi.read()


# Create Fernet object using the key
f = Fernet(red)


# Read the encrypted file
with open("file.enc", "rb") as fil:
    open_file = fil.read()


# Decrypt the data
decry = f.decrypt(open_file)


# Save the decrypted data to a new file
with open("New_decrypted_file.txt", "wb") as file:
    store_file = file.write(decry)

# Inform user
print("Your file has been decrypted successflly!")
