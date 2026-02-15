# Import Fernet class from cryptography library
from cryptography.fernet import Fernet

# Function to decrypt a message using a key
def decrypt_message(msg, key):
    f = Fernet(key)

    try:

        # Decrypt the message
        decrypt = f.decrypt(msg)
        
        # Convert bytes back to string
        deco = decrypt.decode()

        print("Message has been decrypted successfully!")
        print("Here is your decrypted message: ",deco)
    
    # Catch any errors during encryption and print them
    except Exception as e:
        print("ERROR: ", e)



# Run this block only if the script is executed directly
if __name__ == "__main__":

    
    # User enters the encrypted message (as bytes, e.g., b'...')
    message = eval(input("Enter your message to decrypt: "))

    # User enters the encryption key (as bytes, e.g., b'...')
    key = eval(input("Enter the encryption key: "))

    
    # Call the decrypt function with both message and key
    decrypt_message(message, key)
