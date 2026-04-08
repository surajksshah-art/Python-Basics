# File name
FILE_NAME = "bank.txt"

# Load data from file
def load_data():
    users = {}
    balances = {}

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                username, password, balance = line.strip().split(",")
                users[username] = password
                balances[username] = float(balance)
    except FileNotFoundError:
        print("File not found. Creating new file...")
    
    return users, balances


# Save data to file
def save_data(users, balances):
    with open(FILE_NAME, "w") as file:
        for user in users:
            file.write(f"{user},{users[user]},{balances[user]}\n")


# Login
def login(users):
    username = input("Username: ").lower()
    password = input("Password: ")

    if username in users and users[username] == password:
        print(f"\n Login successful! Welcome, {username.capitalize()}")
        return username
    else:
        print("\n Incorrect username or password.")
        return None


# View balance
def view_balance(username, balances):
    print(f"\n Your balance: ${balances[username]:,.2f}")


# Deposit
def deposit(username, balances, users):
    try:
        amount = float(input("Enter amount to deposit: $"))
        if amount <= 0:
            print("Enter positive amount")
            return

        balances[username] += amount
        save_data(users, balances)   # save after update
        print("Deposit successful!")

    except:
        print("Invalid input")


# Withdraw
def withdraw(username, balances, users):
    try:
        amount = float(input("Enter amount to withdraw: $"))
        if amount <= 0:
            print("Enter positive amount")
            return

        if amount > balances[username]:
            print("Insufficient balance")
        else:
            balances[username] -= amount
            save_data(users, balances)   # save after update
            print("Withdraw successful!")

    except:
        print("Invalid input")


# Menu
def menu(username, users, balances):
    while True:
        print("\n1. View Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Logout")

        choice = input("Choose: ")

        if choice == "1":
            view_balance(username, balances)
        elif choice == "2":
            deposit(username, balances, users)
        elif choice == "3":
            withdraw(username, balances, users)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


# Main program
def main():
    users, balances = load_data()

    while True:
        username = login(users)
        if username:
            menu(username, users, balances)

        again = input("Login again? (yes/no): ").lower()
        if again != "yes":
            break


if __name__ == "__main__":
    main()