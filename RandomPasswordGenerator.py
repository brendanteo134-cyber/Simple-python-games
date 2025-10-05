import random
import string

def generate_password():
    """Generates a random password based on user preferences."""

    length = int(input("Enter the desired password length: "))
    
    include_digits = input("Include digits? (yes/no): ").lower() == 'yes'
    include_special_chars = input("Include special characters? (yes/no): ").lower() == 'yes'

    characters = string.ascii_letters  # Start with lowercase and uppercase letters
    
    if include_digits:
        characters += string.digits
    if include_special_chars:
        characters += string.punctuation

    if not characters:
        print("Error: No character types selected. Please include at least one type.")
        return None

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    while True:
        generated_password = generate_password()
        if generated_password:
            print("Generated Password:", generated_password)
        
        # Ask if they want to generate another password
        try_again = input("Do you want to generate another password? (yes/no): ").lower()
        if try_again != 'yes':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()