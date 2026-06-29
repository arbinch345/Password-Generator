import random
import string
import datetime

lowercase = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

def build_pool(use_upper, use_digits, use_symbols):
    pool = lowercase

    if use_upper:
        pool += upper
    if use_digits:
        pool += digits
    if use_symbols:
        pool += symbols
    
    return pool

def generate_single_password(pool, length):
    passwd = ""

    for _ in range(length):
        passwd += random.choice(pool)

    return passwd

def check_strength(passwd):
    length = len(passwd)

    has_upper = any(c in upper for c in passwd)
    has_digit = any(c in digits for c in passwd)
    has_symbol = any(c in symbols for c in passwd)

    types_used = sum([has_upper, has_digit, has_symbol])

    if length < 8 or types_used == 1:
        return "The password is weak!"
    elif length < 12 or types_used == 2:
        return "The password is Medium!"
    else:
        return "The password is strong!"
    
def generate_passwd(count, length, pool):
    passwd = []

    for _ in range(count):
        pwd = generate_single_password(pool, length)
        strength = check_strength(pwd)
        passwd.append((pwd, strength))
    
    return passwd

def display_passwd(passwd):
    print("Generated password: ")

    for i, (pwd, strength) in enumerate(passwd, start=1):
        print(f"{i}.{pwd} --> {strength}")

def save_to_file(passwd):
    with open("password_history.txt", "a") as f:
        time = datetime.datetime.now()

        f.write(f"===Generated on {time}===\n")

        for pwd, strength in passwd:
            f.write(f"{pwd} | {strength}\n")

def get_user_references():
    try:
        count= int(input("How many passwords to generate?: "))
        length = int(input("Password length: "))

    except ValueError:
        print("Invalid input! Enter number only!")
        return None
    
    use_upper = input("Include uppercase? (y/n): ").strip().lower() == "y"
    use_digits = input("Include digits? (y/n): ").strip().lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").strip().lower() == "y"

    return count, length, use_upper, use_digits, use_symbols

def main():
    while True:
        print("===Password Generator Menu==")
        print("1. Generate Passwords")
        print("2. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid choice! Enter 1 or 2.")
            continue
        
        if choice == 1:
            data = get_user_references()

            if data is None:
                continue

            count, length, use_upper, use_digits, use_symbols = data

            pool = build_pool(use_upper,  use_digits, use_symbols)

            if len(pool) == 0:
                print("No character selected!")
                continue

            passwd = generate_passwd(count, length, pool)

            display_passwd(passwd)

            save_to_file(passwd)
            print("Password saved to password_history.txt")

        elif choice == 2:
            break

        else:
            print("Invalid choice")

if __name__ =="__main__":
    main()