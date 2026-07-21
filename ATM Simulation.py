pin = 1234
balance = 10000

print("🏧 Welcome to ATM Machine")

entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        # Check Balance
        if choice == "1":
            print("Your current balance is:", balance)

        # Withdraw Money
        elif choice == "2":
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal successful!")
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance!")

        # Deposit Money
        elif choice == "3":
            amount = int(input("Enter amount to deposit: "))
            balance += amount
            print("Money deposited successfully!")
            print("Updated balance:", balance)

        # Exit
        elif choice == "4":
            print("Thank you for using ATM. Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")

else:
    print("❌ Incorrect PIN. Access Denied!")