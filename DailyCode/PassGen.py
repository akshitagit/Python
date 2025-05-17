import random
import string
import sys

# Character sets used for password generation
LOWERCASE_CHARS = string.ascii_lowercase
UPPERCASE_CHARS = string.ascii_uppercase
DIGITS = string.digits
SPECIAL_CHARS = "!@#$%&*?"

def generate_password(complexity_level, length=8):
    """
    Generate a password based on the complexity level and desired length.
    Ensures inclusion of lowercase, uppercase, digits, and special chars depending on complexity.
    """
    character_pool = []
    password_chars = []

    if complexity_level == 1:
        # Simple: only uppercase and lowercase letters
        character_pool.extend(list(LOWERCASE_CHARS + UPPERCASE_CHARS))
        if length >= 2:
            password_chars.append(random.choice(LOWERCASE_CHARS))
            password_chars.append(random.choice(UPPERCASE_CHARS))
        elif length == 1:
            password_chars.append(random.choice(character_pool))

    elif complexity_level == 2:
        # Intermediate: letters and digits
        character_pool.extend(list(LOWERCASE_CHARS + UPPERCASE_CHARS + DIGITS))
        if length >= 3:
            password_chars.append(random.choice(LOWERCASE_CHARS))
            password_chars.append(random.choice(UPPERCASE_CHARS))
            password_chars.append(random.choice(DIGITS))
        elif length > 0:
            for _ in range(length):
                password_chars.append(random.choice(character_pool))

    elif complexity_level == 3:
        # Advanced: letters, digits, and special characters
        character_pool.extend(list(LOWERCASE_CHARS + UPPERCASE_CHARS + DIGITS + SPECIAL_CHARS))
        if length >= 4:
            password_chars.append(random.choice(LOWERCASE_CHARS))
            password_chars.append(random.choice(UPPERCASE_CHARS))
            password_chars.append(random.choice(DIGITS))
            password_chars.append(random.choice(SPECIAL_CHARS))
        elif length > 0:
            for _ in range(length):
                password_chars.append(random.choice(character_pool))

    else:
        # Invalid complexity level
        return None

    if not character_pool or length <= 0:
        return None

    remaining_length = length - len(password_chars)
    for _ in range(remaining_length):
        password_chars.append(random.choice(character_pool))

    random.shuffle(password_chars)  # Shuffle to avoid predictable patterns
    return "".join(password_chars)

def get_complexity_choice():
    """Prompt user to select password complexity level and validate input."""
    while True:
        print("\nSelect the complexity level for your password:")
        print(" 1) Simple (Uppercase and lowercase letters only)")
        print(" 2) Intermediate (Uppercase, lowercase letters, and numbers)")
        print(" 3) Advanced (Uppercase, lowercase letters, numbers, and special characters)")

        choice_input = input("Enter the choice number (1, 2, or 3): ")
        if not choice_input:
            print("\nError, you didn't enter anything. Please enter a number.")
            continue
        try:
            choice = int(choice_input)
            if choice in [1, 2, 3]:
                return choice
            else:
                print("\nSorry, that choice isn't available. Please choose 1, 2, or 3.")
        except ValueError:
            print("\nOops! You must enter a valid number (1, 2, or 3).")

def get_password_length():
    """Prompt user for desired password length and validate input."""
    while True:
        length_input = input("\nHow long do you want your password to be? (Default is 8 if left blank): ")
        if not length_input:
            print("Using default length: 8.")
            return 8
        try:
            length = int(length_input)
            if length > 0:
                if length < 4:
                    print("Warning: password length is quite short and may be less secure.")
                return length
            else:
                print("\nPassword length must be a positive number greater than zero.")
        except ValueError:
            print("\nPlease enter a valid number.")

def main():
    print("Welcome to your personal Password Generator!")

    complexity = get_complexity_choice()
    desired_length = get_password_length()

    # Minimum length required to guarantee all character types in password
    min_required = {1: 2, 2: 3, 3: 4}.get(complexity, 0)

    if 0 < desired_length < min_required:
        print(f"\nNote: Length {desired_length} is less than the {min_required} needed to guarantee each character type.")
        print("Password will still be generated but may not contain all types.")

    password = generate_password(complexity, desired_length)
    if password:
        print("\n🎉 Password generated successfully! 🎉")
        print(f"Your password is:\t{password}")
    else:
        print("\nCould not generate a password.")
        if desired_length <= 0:
            print("Password length must be greater than zero.")
        else:
            print("Unexpected error occurred.")
        sys.exit("Exiting program.")

    print("\nThank you for using the Password Generator!")

if __name__ == "__main__":
    main()
