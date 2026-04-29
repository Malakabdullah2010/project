import sqlite3

# i connect to my database
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# i create my accounts table
# i store id, name, and balance
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    balance REAL
)
""")

conn.commit()

# i create a new account
def create_account(name, deposit):
    # i insert a new account into my table
    cursor.execute("INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, deposit))
    conn.commit()
    print("account created")

# i check the balance of an account
def check_balance(account_id):
    # i get the balance from the database
    cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
    result = cursor.fetchone()

    if result:
        print("balance:", result[0])
    else:
        print("account not found")

# i deposit money into an account
def deposit(account_id, amount):
    # i add money to the balance
    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, account_id))
    conn.commit()
    print("deposit done")

# i withdraw money from an account
def withdraw(account_id, amount):
    # i check the current balance first
    cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))
    result = cursor.fetchone()

    if result and result[0] >= amount:
        # i subtract money if there is enough balance
        cursor.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, account_id))
        conn.commit()
        print("withdraw done")
    else:
        print("not enough money")

# i list all accounts
def list_accounts():
    # i get all accounts from the database
    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()

    for acc in accounts:
        print(acc)

# i made a menu for the user
def menu():
    while True:
        print("\nbanking app")
        print("1 create account")
        print("2 check balance")
        print("3 deposit")
        print("4 withdraw")
        print("5 list accounts")
        print("6 exit")

        choice = input("choice: ")

        if choice == "1":
            name = input("name: ")
            deposit_amt = float(input("deposit: "))
            create_account(name, deposit_amt)

        elif choice == "2":
            acc_id = int(input("id: "))
            check_balance(acc_id)

        elif choice == "3":
            acc_id = int(input("id: "))
            amt = float(input("amount: "))
            deposit(acc_id, amt)

        elif choice == "4":
            acc_id = int(input("id: "))
            amt = float(input("amount: "))
            withdraw(acc_id, amt)

        elif choice == "5":
            list_accounts()

        elif choice == "6":
            print("bye")
            break

        else:
            print("invalid")

# i'll ne to start my program
menu()