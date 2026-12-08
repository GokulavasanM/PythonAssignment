UserName = "luffy"
UserPass = 5972
DownPass = 2795
ViewPass = 0000

def PassCheck(action, username=None, password=0 ,downpass=0, viewpass=0):

    if action == "login":
        if username == UserName and password == UserPass:
            return True

    elif action == "download":
        if downpass == DownPass:
            return True

    elif action == "view":
        if viewpass == ViewPass:
            return True

    return False

for i in range(3):

    print("1. Login")
    print("2. Download Document")
    print("3. View Statement")

    choice = input("Choose an action: ").lower()

    if choice == "login":
        username = input("Enter username: ")
        password = int(input("Enter password: "))
        result = PassCheck("login", username=username, password=password)

    elif choice == "download":
        downpass = int(input("Enter password: "))
        result = PassCheck("download", downpass=downpass)

    elif choice == "view":
        viewpass = int(input("Enter password: "))
        result = PassCheck("view", viewpass=viewpass)

    else:
        print("Invalid action!")
        print("Attempts left:", 2 - i)
        continue



    if result:
        print("Verification Successful!")
        break

    else:
        print("Verification Failed!")

        if i < 2:
            print("Attempts left:", 2 - i)
        else:
            print("Today's limit is over, continue tomorrow.")
