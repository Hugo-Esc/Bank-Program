#Python Banking Program
def show_balance(balance):
    print(f"Your balance is: ${balance:.2f}")

def deposit():
    global balance
    # keep asking until a valid number is provided
    while True:
        user_input = input("Enter the amount to deposit: ")
        try:
            amount = float(user_input)
        except ValueError:
            print("Error: please enter a valid number.")
            continue

        if amount < 0:
            print("Deposit amount cannot be negative.")
            continue
        return amount
    
def withdraw(balance):
    # loop until valid numeric input is entered
    while True:
        user_input = input("Enter the amount to withdraw: ")
        try:
            amount = float(user_input)
        except ValueError:
            print("Error: please enter a valid number.")
            continue

        if amount > balance:
            print("Insufficient funds.")
            return 0
        elif amount < 0:
            print("Withdrawal amount cannot be negative.")
            continue
        else:
            return amount

def main():
    global balance
    balance = 0
    is_running = True

    while is_running:
        print("\nBanking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        # validate menu selection -- reject non-numeric or out-of-range
        while True:
            choice = input("\nEnter your choice (1-4): ")
            if choice not in {"1", "2", "3", "4"}:
                print("Invalid choice. Please enter a number between 1 and 4.")
                continue
            break

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
    print("Thank you! Have a nice day!\n")

if __name__ == "__main__":
    main()
