import random
import string

passwords = {}

#load existing password file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd

except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_-+="
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n----PERSONAL PASSWORD MANAGER----")
    print("1. Save Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Change Password")
    print("5. Delete Password")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter webite: ")
        pwd = input("Enter password: ")


        passwords[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Saved!")

    elif choice == "2":
        if not passwords:
            print("No data")

        else:
            for site, pwd in passwords.items():
                print(site, ":", pwd)

    elif choice == "3":
        print("Generate Password", generate_password())

    elif choice == "4":
        site = input("Enter website: ")

        if site in passwords:
            new_pwd = input("Enter new password: ")
            passwords[site] = new_pwd

            with open("passwords.txt", "w") as file:
                for website, pwd in passwords.items():
                    file.write(f"{website}:{pwd}\n")

            print("Password Changed Successfully!")

        else:
            print("Website Not Found!")

    elif choice == "5":
        site = input("Enter website to delete: ")

        if site in passwords:
            del passwords[site]

            with open("passwords.txt", "w") as file:
                for website, pwd in passwords.items():
                    file.write(f"{website}:{pwd}\n")

            print("Password Deleted Successfully!")

        else:
            print("Website Not Found!")

    elif choice == "6":
        print(" Exiting...")
        break

    else:
        print("Invalid input")

