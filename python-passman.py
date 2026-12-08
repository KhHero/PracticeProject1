import hashlib
import getpass

password_manager = {}

def create_account():
    username = input("Enter your preferred username: ")
    password = getpass.getpass("Enter your preferred password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    password_manager[username] = hashed_password
    print("Account created successfully!")

def login():
    username = input("Enter your username: ")
    password = getpass.getpass("Enter your password: ")
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if username in password_manager.keys() and password_manager[username] == hashed_password:
        print("Login successful!")
    else:
        print("Invalid username or password.")

def main():
    while True:
        choice = input("Do you want to create an account, login or exit? (create/login/exit): ").lower()
        if choice == "create" or choice == "c" or choice == "Choice":
            create_account()
        elif choice == "login" or choice == "l" or choice == "Login":
            login()
        elif choice == "exit" or choice == "e" or choice == "Exit":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()