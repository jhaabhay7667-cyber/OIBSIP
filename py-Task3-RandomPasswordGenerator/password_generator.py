import random
import string

print("=" * 40)
print("       RANDOM PASSWORD GENERATOR")
print("=" * 40)

while True:

    while True:
        try:
            length = int(input("\nEnter password length (minimum 8): "))

            if length < 8:
                print("Password length must be at least 8 characters.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    while True:
        print("\nChoose character types (y/n):")

        use_upper = input("Uppercase letters (A-Z): ").lower()
        use_lower = input("Lowercase letters (a-z): ").lower()
        use_digits = input("Numbers (0-9): ").lower()
        use_symbols = input("Symbols (!@#$%): ").lower()

        if any(x not in ("y", "n") for x in
               [use_upper, use_lower, use_digits, use_symbols]):
            print("Please enter only y or n.")
            continue

        selected_types = sum([
            use_upper == "y",
            use_lower == "y",
            use_digits == "y",
            use_symbols == "y"
        ])

        if selected_types < 2:
            print("Please select at least two character types.")
            continue

        break

    characters = ""
    password_list = []

    if use_upper == "y":
        characters += string.ascii_uppercase
        password_list.append(random.choice(string.ascii_uppercase))

    if use_lower == "y":
        characters += string.ascii_lowercase
        password_list.append(random.choice(string.ascii_lowercase))

    if use_digits == "y":
        characters += string.digits
        password_list.append(random.choice(string.digits))

    if use_symbols == "y":
        characters += string.punctuation
        password_list.append(random.choice(string.punctuation))

    for i in range(length - len(password_list)):
        password_list.append(random.choice(characters))

    random.shuffle(password_list)

    password = "".join(password_list)

    print("\n" + "=" * 40)
    print("Your Generated Password:", password)
    print("Password Length:", len(password))
    print("=" * 40)

    choice = input("\nGenerate another password? (y/n): ").lower()

    if choice != "y":
        print("\nThank you for using Password Generator!")
        print("Stay Safe and Keep Your Password Secure.")
        break
