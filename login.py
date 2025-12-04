accounts = [] #username, id, password
account_login = []
loged_in = False
def create_account(username, user_id, password):
    account = {
        'username': username,
        'id': user_id,
        'password': password
    }
    accounts.append(account)
    return "Account created successfully."
def login(username, password):
    for account in accounts:
        if account['username'] == username and account['password'] == password:
            account_login.append(account)
            return "Login successful."
            loged_in = True
    return "Invalid ID or password."

while loged_in == False:
    j = input("Create an account or login: ")
    if j == "create":
        i = len(accounts) + 1
        while True:
            u = input("Enter username: ")
            if any(account['username'] == u for account in accounts):
                print("Username already exists. Please choose a different username.")
            else:
                break
        p = input("Enter password: ")

        print(create_account(u, i, p))
    elif j == "login":
        u = input("Enter username: ")
        p = input("Enter password: ")
        print(login(u, p))



