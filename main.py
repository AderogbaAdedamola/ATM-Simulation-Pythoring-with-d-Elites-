"""
===========================================
COS 103 ATM PROJECT
Session 7 - Integration (main.py)
===========================================

Objective:
    Integrate every module into one
    complete ATM application.

Python Concepts:
    - Importing Modules
    - Functions
    - while loop
    - Program Flow

Description:
    This is the main entry point of
    the ATM application.

Every module comes together here.
"""
from prototype import (
    login,
    show_menu,
    check_balance,
    deposit,
    withdraw,
    change_pin,
)


def main():

    print("=" * 40)
    print("      WELCOME TO PYTHON ATM")
    print("=" * 40)

    account = login()

    if account is None:
        print("\nAuthentication Failed.")
        return

    while True:

        option = show_menu()

        if option == "1":
            check_balance(account)

        elif option == "2":
            deposit(account)

        elif option == "3":
            withdraw(account)

        elif option == "4":
            change_pin(account)

        elif option == "5":
            print("\nThank you for using the ATM.")
            break


if __name__ == "__main__":
    main()