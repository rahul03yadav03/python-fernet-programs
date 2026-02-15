# Import Fernet class from cryptography library
from cryptography.fernet import Fernet


# Generate a new secret key
key = Fernet.generate_key()


# Save the key to a file
with open("ke.ke", "wb") as fi:
    fi.write(key)


# Create Fernet object using the saved key
f = Fernet(key)

# Take file name from user
file = input("Enter a file name (.txt): ")


# Open the file in binary read mode
with open(file, "rb") as fie:
    re = fie.read()

    
# Encrypt file content
encr = f.encrypt(re)


# Write encrypted content to file.enc
with open("file.enc", "wb") as fi:
    n_file = fi.write(encr)

# Inform user that encryption is complete
print("FILE has been saved successfully in .enc")
