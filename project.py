
# Software Maintenance Project
# Version 3.0

def welcome():
    print("Welcome to Software Maintenance Project!")

def show_version():
    print("This is Version 3.0")

def greet_user():
    name = input("Enter your name: ")
    print("Welcome", name, "!")

def main():
    welcome()
    show_version()
    print("Software Maintenance is important!")
    greet_user()

if __name__ == "__main__":
    main()
