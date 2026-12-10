# This progarm take the input of a user and encodes it
print("Welcome! This program takes any sentence or word that you enter" \
"and turns it into an encrypted code. ")
# Create function that will encode message
def encode_message():
    user_input = input("Enter any word or message: ")
    # Have an empty variable for encoded message
    encoded_message = ""
    # Use for loop to go through each letter in word
    for value in user_input:
        # Convert letter to its decimal value
        decimal_value = ord(value)
        # Check if decimal value makes letter uppercase
        if decimal_value > 64 and decimal_value < 91:
            # Add 15 letters after original letter
            decimal_value += 15
            # If letter goes past Z, restart cycle
            if decimal_value > 90:
                decimal_value -= 90
                decimal_value += 64
        # Check if decimal value makes letter lowercase
        elif decimal_value > 96 and decimal_value < 123:
            # Add 15 letters after original letter
            decimal_value += 15
            # If letter goes past z, restart cycle
            if decimal_value > 122:
                decimal_value -= 122
                decimal_value += 96
        # Turn decimal value back to letters
        encoded_message += chr(decimal_value)

    # Print the encoded message
    print(f"Encoded word: {encoded_message}")


# Call function to encode message
encode_message()

# End of Code