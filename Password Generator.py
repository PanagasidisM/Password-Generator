import random
import string


def generate_password(length):
    if length < 4:
        print("Password length must be at least 4 characters")
        return None

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    all_chars = letters + digits + symbols
    password += random.choices(all_chars, k=length - 3)

    random.shuffle(password)

    return ''.join(password)


def main():
    length = int(input("Enter password length: "))
    print("Generated password:" + generate_password(length))


if __name__ == "__main__":
    main()
