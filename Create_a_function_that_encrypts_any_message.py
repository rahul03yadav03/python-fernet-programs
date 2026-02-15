# Import Fernet class from cryptography library
from cryptography.fernet import Fernet


#create a function that encrypt a message
def encrypt_message(msg):

    # Generate a secret key
    key = Fernet.generate_key()

    
    # Show the key to the user
    print("Keep this key to decrypt later:", key)

    # Create Fernet object with the key
    f = Fernet(key)

    try:

        # Convert message to bytes
        byts_message = msg.encode()

         # Encrypt the message
        encry = f.encrypt(byts_message)

        
        # Show the encrypted message
        print("Your message has been encrypted successfully!")
        print("Here is your encrytped message: ",encry)

        
    # Catch any errors during encryption and print them
    except Exception as e:
        print("ERROR: ", e)



# Run this block only if the script is executed directly
if __name__ == "__main__":

     # Ask the user to enter a message to encrypt
    message = input("Enter a message which you want to encrypts: ")

    # Call the function to encrypt the user’s message
    encrypt_message(message)
    
