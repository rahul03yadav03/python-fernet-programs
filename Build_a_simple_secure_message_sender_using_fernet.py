# Import Fernet class from cryptography library for encryption/decryption
from cryptography.fernet import Fernet


# Function to generate a new secret encryption key and save it to a file
def generate_key():

    
    # Generate a new random key
    key = Fernet.generate_key()

     # Save the key to a file named 'secret.key'
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

     # Inform the user    
    print("Encryption key has been generated and saved as 'secret.key'.")

     # Return the key so it can be used immediately
    return key

# Function to load an existing encryption key from the file
def load_key():

    
    # Open the key file in read-binary mode and read the key
    with open("secret.key", "rb") as key_file:
        key = key_file.read()

        
    # Return the key for encryption/decryption
    return key

# Function to encrypt a message using a given key
def encrypt_message(msg, ke):

    # Create a Fernet object with the given key
    f = Fernet(ke)

    # Convert the message from string to bytes
    message = msg.encode()

    # Encrypt the message
    encryp = f.encrypt(message)

    # Display the encrypted message
    print("\n Your encrypted message: \n",encryp)

    # Return the encrypted message
    return encryp

# Function to decrypt a message using a given key
def decrypt_message(enc_msg, ke):

    # Create a Fernet object with the given key
    f = Fernet(ke)

    # Decrypt the message (bytes)
    decry = f.decrypt(enc_msg)

    # Convert decrypted bytes back to string
    decod = decry.decode()

    # Display the decrypted message
    print("\nYour decrypted message: \n", decod)

    # Return the decrypted message
    return decod
    



# Main program
if __name__ == "__main__":

    print("===SECURE MESSAGE SENDER===")

    
    # Ask user whether to generate a new key or use an existing one
    choice = input("Do you want to generate a new key (y/n): ").lower()
    if choice == "y":

         # Generate a new key
        key = generate_key()

    else:

        # Load existing key
        key = load_key()
        print("Key loaded from 'secret.key'.")


    # Ask user to enter the message to encrypt
    message = input("\n Enter the message you want to send securely: ")

    # Encrypt the message
    encrypted_msg = encrypt_message(message,key)
    
    # Ask user if they want to decrypt it immediately
    decrypt_choice = input("\nDo you want to decrypt the message now? (y/n): ").lower()
    if decrypt_choice == "y":
        decrypt_message(encrypted_msg, key)
    
        
    
