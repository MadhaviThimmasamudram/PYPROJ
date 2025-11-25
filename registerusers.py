registeredUsers=[{"email":"madhu@gmail.com","password":"1234"}]
def register():
    r_name=input("Enter register name: ")
    r_email=input("Enter register email: ")
    r_p=input("Enter password: ")
    r_c_p=input("Confirm password: ")

    if r_p != r_c_p:
        print("Passwords do not match!")
        return

    # Check if email already exists
    for user in registeredUsers:
        if user["email"] == r_email:
            print("Email already registered!")
            return
    registeredUsers.append({"name":r_name,"email":r_email,"password":r_p})
    print("Registration successful!")

def login():
    l_email=input("Enter login email: ")
    l_password=input("Enter login password: ")

    for user in registeredUsers:
        if user["email"] == l_email and user["password"] == l_password:
            print("Login successful!")
            dashboard()
            return

    print("Invalid credentials!")


def dashboard():
    print("Welcome user!")
    print("Explore all features")

def logout():
    print("Logged out successfully!")

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Logout")
    print("4. Exit")
    
    choice = int(input("Enter your choice: "))

    if choice == 1:
        register()
    elif choice == 2:
        login()
    elif choice == 3:
        logout()
    elif choice == 4:
        print("Exit successful!")
        break
    else:
        print("Invalid choice!")
