import re
from datetime import datetime

# Dictionary to store users
users = {}

def calculate_age(dob):
    today = datetime.today()
    birth_date = datetime.strptime(dob, "%Y-%m-%d")
    age = today.year - birth_date.year - (
        (today.month, today.day) < (birth_date.month, birth_date.day)
    )
    return age

def register_user():
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    dob = input("Enter Date of Birth (YYYY-MM-DD): ")

    # Email validation
    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(email_pattern, email):
        print("Invalid Email Format!")
        return

    # Password validation
    password_pattern = r'^(?=.*[A-Z])(?=.*\d).{8,}$'
    if not re.match(password_pattern, password):
        print("Password must have at least 8 characters, 1 uppercase letter, and 1 digit.")
        return

    # Store user in dictionary
    users[email] = {
        "name": name,
        "password": password,
        "dob": dob
    }

    print("User registered successfully!")

def display_users():
    print("\nRegistered Users:")
    for email, details in users.items():
        age = calculate_age(details["dob"])
        print("-----------------------")
        print("Name:", details["name"])
        print("Email:", email)
        print("DOB:", details["dob"])
        print("Age:", age)

# Main program
while True:
    print("\n1. Register User")
    print("2. Display Users")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register_user()
    elif choice == "2":
        display_users()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")