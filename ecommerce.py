# E-Commerce Program

def register():
    username = input("Username: ")
    password = input("Password: ")
    usertype = input("Are you a buyer or seller(buyer/seller): ")

    with open("users.txt", "a") as f:
        f.write(f"{username},{password},{usertype}\n")
    print("Registered successfully")


def login():
    username = input("Username: ")
    password = input("Password: ")

    with open("users.txt", "r") as f:
        for line in f:
            u, p, usertype = line.strip().split(",")
            if u == username and p == password:
                print("Login successful!")
                if usertype == "buyer":
                    buyer_menu()
                else:
                    seller_menu(username)
                return

    print("Invalid username or password.")


def buyer_menu():
    print("\n 1. View products\n 2. Buy product")
    choice = input("Choose: ")

    if choice == "1":
        view_products()
    elif choice == "2":
        buy_product()


def view_products():
    with open("products.txt", "r") as f:
        print("\n  Products")
        for line in f:
            name, price, seller = line.strip().split(",")
            print(f"{name} - ${price} (sold by {seller})")


def buy_product():
    view_products()
    name = input("\nEnter product name: ")

    with open("products.txt", "r") as f:
        for line in f:
            p_name, price, seller = line.strip().split(",")
            if p_name == name:
                qty = int(input("Enter quantity: "))
                print(f"Total price: ${float(price) * qty:.2f}")
                return

    print("Product not found.")


def seller_menu(username):
    print("\n1. Add product\n2. View my products")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Product name: ")
        price = input("Price: ")
        with open("products.txt", "a") as f:
            f.write(f"{name},{price},{username}\n")
        print("Product added!")

    elif choice == "2":
        with open("products.txt", "r") as f:
            print("\n   Your Products  ")
            for line in f:
                p_name, price, seller = line.strip().split(",")
                if seller == username:
                    print(f"{p_name} - ${price}")



open("users.txt", "a").close()
open("products.txt", "a").close()

print("  E-Commerce App")
print("1. Register \n 2. Login")
choice = input("Choose: ")

if choice == "1":
    register()
elif choice == "2":
    login()