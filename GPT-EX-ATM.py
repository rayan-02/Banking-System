from datetime import datetime
import sys
import random

Attempts = 4

accounts = {
   "1001": {
       "pin": "1234",
       "balance": 5000,
       "history": []
   },
   "1002": {
       "pin": "5858",
       "balance": 600,
       "history": []
   },
   "1003": {
       "pin": "1010",
       "balance": 30000,
       "history": []
   }

}

for i in range(Attempts):
    account_number = input("Enter your Account Number: ").strip() 
    if account_number not in accounts:
        remaining = Attempts - i - 1
        print("Account does not exist. Try again.\n")
        if remaining == 0:
             print("Time Out")
             sys.exit()
        continue
        

    user_pin = input(f"Enter your PIN (Attempts left {Attempts-i}): ").strip()
    if user_pin == accounts[account_number]["pin"]:
          print("Login Successful")
          current_user = account_number
          break
    else:
          remaining = Attempts - i - 1
          print(f"Wrong PIN. Attempts left: {remaining}\n")
          if remaining == 0: 
            print("Card Blocked") 
            sys.exit()
          
def create_account():
    print("\n--- Create New Account ---")
 
    while True:
        new_account_number = str(random.randint(1000, 9999))
        if new_account_number not in accounts:
            break
 
    while True:
        new_pin = input("Set a 4-digit PIN: ").strip()
        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must be exactly 4 digits. Try again.")
            continue
        confirm_pin = input("Confirm your PIN: ").strip()
        if new_pin != confirm_pin:
            print("PINs do not match. Try again.\n")
            continue
        break

    while True:
        initial_deposit = input("Enter initial deposit amount (minimum 100): ").strip()
        if not initial_deposit.replace('.', '', 1).isdigit():
            print("Enter a valid number.")
            continue
        initial_deposit = float(initial_deposit)
        if initial_deposit < 100:
            print("Minimum initial deposit is 100. Try again.")
            continue
        break
 
    accounts[new_account_number] = {
        "pin": new_pin,
        "balance": initial_deposit,
        "history": [f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Account opened with deposit: {initial_deposit:.2f}"]
    }
 
    print(f"\n✅ Account created successfully!")
    print(f"   Account Number : {new_account_number}")
    print(f"   Initial Balance: {initial_deposit:.2f}")
    print("   Please save your account number to log in next time.\n")

def transfer_money():
    receiver_account = input("Enter Reciever Account: ")
    if receiver_account not in accounts:
        print("Account not Found")
        return
    if receiver_account == current_user:
        print("You cannot Transfer Money to yourself")
        return
    transfer_amount = input("Enter the Amount: ").strip()
    if not transfer_amount.replace('.','', 1).isdigit():
        print("Enter a Valid Number")
        return
    transfer_amount = float(transfer_amount)
    
    if transfer_amount <= 0:
        print("Enter a Valud Amount")
        return
    if accounts[current_user]["balance"] < transfer_amount:
        print("Not Enough Funds")
        return
    if accounts[current_user]["balance"] >= transfer_amount:
             accounts[current_user]["balance"] -= transfer_amount
             accounts[receiver_account]["balance"] += transfer_amount
    
    accounts[current_user]["history"].append(f"Transferred {transfer_amount} to {receiver_account} ")
    accounts[receiver_account]["history"].append(f"Recieved {transfer_amount} from {current_user}")

    print(f"Transaction Successful! {transfer_amount} sent to {receiver_account}")
    print(f"Your current Balance: {accounts[current_user]["balance"]:.2f}")
    
    
def add_transaction(transaction_type, amount):
    now = datetime.now()
    time_str = now.strftime("%Y-%m-%d %H:%M:%S")
    accounts[current_user]["history"].append(f"{time_str} - {transaction_type}: {amount:.2f}")

def deposit():
    amount = float(input("Enter deposit amount: "))
    if amount <= 0:
        print("Enter a valid amount\n")
        return accounts[current_user]["balance"]

    accounts[current_user]["balance"] += amount
    add_transaction("Deposited", amount)
    print(f" Deposited: {amount:.2f}")
    print(f" New Balance: {accounts[current_user]["balance"]:.2f}\n")
    return accounts[current_user]["balance"]

def withdraw():
    amount = float(input("Enter withdraw amount: "))
    if amount <= 0:
        print("Enter a valid amount\n")
    elif amount > accounts[current_user]["balance"]:
        print("Not enough balance\n")
    else:
        accounts[current_user]["balance"] -= amount
        add_transaction("Withdrew", amount)
        print(f"Withdrew: {amount:.2f}")
        print(f"New Balance: {accounts[current_user]["balance"]:.2f}\n")
    return accounts[current_user]["balance"]

def check_balance():
    print(f"Your Current Balance is: {accounts[current_user]["balance"]:.2f}\n")

def change_pin():
    old_pin = input("Enter your current PIN: ").strip()
    if old_pin != accounts[current_user]["pin"]:
        print("PIN does not match\n")
        return accounts[current_user]["pin"]
    while True:
        new_pin = input("Enter new 4-digit PIN: ").strip()
        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must be exactly 4 digits")
            continue
        confirm_pin = input("Confirm new PIN: ").strip()
        if new_pin == confirm_pin:
            accounts[current_user]["pin"] = new_pin
            print("PIN changed successfully\n")
            return new_pin
        else:
            print("PINs do not match. Try again.")

def menu():
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer Money")
    print("5. Change PIN")
    print("6. Transaction History")
    print("7. Create New Account")
    print("8. Exit")

while True:
    menu()
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        transfer_money()
    elif choice == "5":
        change_pin()
    elif choice == "6":
        if accounts[current_user]["history"]:
            print("\n--- Transaction History ---")
            for tx in accounts[current_user]["history"]:
                print(tx)
            print()
        else:
            print("No transactions yet.\n")
    elif choice == "7":
        create_account()
    elif choice == "8":
        print("Exiting... Thank You!")
        break
    else:
        print("Invalid choice. Try again.\n")