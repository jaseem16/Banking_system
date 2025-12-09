from bank import BankSystem

def main():
    bank = BankSystem()

    while True:
        print("\n===== BANKING SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bank.register()

        elif choice == "2":
            user = bank.login()
            if user:
                while True:
                    print("\n===== USER MENU =====")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Transaction History")
                    print("5. Logout")

                    option = input("Choose: ")

                    if option == "1":
                        bank.deposit(user)

                    elif option == "2":
                        bank.withdraw(user)

                    elif option == "3":
                        bank.check_balance(user)

                    elif option == "4":
                        bank.show_history(user)

                    elif option == "5":
                        print("Logout successful!\n")
                        break

                    else:
                        print("Invalid option!")

        elif choice == "3":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
