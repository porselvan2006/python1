print("===== Welcome to ATM =====")

balance = 10000
pin = 1234

user_pin = int(input("Enter your ATM PIN: "))

if user_pin == pin:
    while True:
        print("""
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
""")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your Balance is: ₹", balance)

        elif choice == 2:
            amount = float(input("Enter amount to deposit: ₹"))
            balance += amount
            print("Deposited Successfully!")
            print("Updated Balance: ₹", balance)

        elif choice == 3:
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= balance:
                balance -= amount
                print("Please collect your cash")
                print("Remaining Balance: ₹", balance)
            else:
                print("Insufficient Balance")

        elif choice == 4:
            print("Thank you for using ATM 🙏")
            break

        else:
            print("Invalid choice")

else:
    print("Wrong PIN ❌ Access Denied")
