"""
===========================================
COS 103 ATM PROJECT
Session 6 - Change PIN (change_pin.py)
===========================================

Objective:
    Allow users to change their ATM PIN.

Python Concepts:
    - Functions
    - Dictionaries
    - Parameters
    - Input
    - Comparison Operators
    - if statements

Description:
    This module verifies the user's old PIN
    before allowing them to create a new one.
"""


def change_pin(account):
    """
    Change the user's PIN.

    Parameters:
        account (dict): Logged-in account.
    """

    print("\n========== CHANGE PIN ==========")

    current_pin = input("Enter current PIN: ")

    if current_pin != account["pin"]:
        print("\nIncorrect PIN.")
        return

    new_pin = input("Enter new PIN: ")
    confirm_pin = input("Confirm new PIN: ")

    if new_pin != confirm_pin:
        print("\nPINs do not match.")
        return

    account["pin"] = new_pin

    print("\nPIN changed successfully.")