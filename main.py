def encrypt_message(message, shift):
    encrypted_message = ""

    for letter in message:

        if letter.isalpha():

            position = ord(letter) - ord("A")

            new_position = (position + shift) % 26

            new_ascii = new_position + ord("A")

            new_letter = chr(new_ascii)

            encrypted_message += new_letter

        else:

            encrypted_message += letter

    return encrypted_message


def decrypt_message(message, shift):
    decrypted_message = ""

    for letter in message:

        if letter.isalpha():

            position = ord(letter) - ord("A")

            new_position = (position - shift) % 26

            new_ascii = new_position + ord("A")

            new_letter = chr(new_ascii)

            decrypted_message += new_letter

        else:

            decrypted_message += letter

    return decrypted_message


while True:

    print("\n=======================================")
    print("        SECRET MESSENGER")
    print("=======================================")
    print("1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. About")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        message = input("Enter your message: ").upper()

        try:
            shift = int(input("Enter the shift value: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        encrypted_message = encrypt_message(message, shift)

        print("\nYour encrypted message is:")
        print(encrypted_message)

        input("\nPress Enter to return to the menu...")

    elif choice == "2":

        message = input("Enter the encrypted message: ").upper()

        try:
            shift = int(input("Enter the shift value: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        decrypted_message = decrypt_message(message, shift)

        print("\nYour decrypted message is:")
        print(decrypted_message)

        input("\nPress Enter to return to the menu...")

    elif choice == "3":

        print("\n=======================================")
        print("SECRET MESSENGER")
        print("Version: 1.0")
        print("Developer: Sandra")
        print()
        print("A beginner-friendly Caesar Cipher")
        print("built in Python.")
        print()
        print("Features:")
        print("- Encrypt messages")
        print("- Decrypt messages")
        print("- Preserves spaces and punctuation")
        print("- Uses the Caesar Cipher algorithm")
        print("=======================================")

        input("\nPress Enter to return to the menu...")

    elif choice == "4":

        print("Goodbye!")
        break

    else:

        print("Invalid option. Please try again.")

        input("\nPress Enter to return to the menu...")