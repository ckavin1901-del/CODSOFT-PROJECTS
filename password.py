import random
import string

def generate_password(length=12):
    if length < 4:
        return "Password length should be at least 4 characters!"

    # Character sets
    letters = string.ascii_letters   # a-z, A-Z
    digits = string.digits           # 0-9
    symbols = string.punctuation     # special characters

    # Ensure password has at least one from each
    all_chars = letters + digits + symbols
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password
    password += random.choices(all_chars, k=length - 3)

    # Shuffle the result so it's not predictable
    random.shuffle(password)

    return "".join(password)

def main():
    print("=== PASSWORD GENERATOR ===")
    try:
        length = int(input("Enter password length: "))
        pwd = generate_password(length)
        print("Generated Password:", pwd)
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
