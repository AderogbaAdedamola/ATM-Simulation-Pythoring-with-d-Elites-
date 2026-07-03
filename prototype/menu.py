"""
===========================================
COS 103 ATM PROJECT
Session 2 - Main Menu (menu.py)
===========================================

Objective:
    Create the ATM menu.

Python Concepts:
    - while loop
    - if statements
    - Functions

Description:
    This module displays the ATM menu.

It keeps asking the user to choose an
option until a valid choice is entered.

The selected option is returned to
main.py.
"""


def show_menu():
    """
    Display the ATM menu.

    Returns:
        str
    """

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change PIN")
        print("5. Exit")

        option = input("\nSelect an option: ")

        if option in ["1", "2", "3", "4", "5"]:
            return option

        print("Invalid option. Please try again.")