"""
===========================================
COS 103 ATM PROJECT
Session 1 - Authentication (auth.py)
===========================================

Objective:
    Build a simple login system.

Python Concepts:
    - Variables
    - input()
    - if statements
    - Loops
    - Lists
    - Dictionaries

Description:
    This module authenticates a user by:

    1. Asking for an account number.
    2. Searching the accounts list.
    3. Asking for the PIN.
    4. Comparing the entered PIN with
       the stored PIN.

If successful,
the logged-in account is returned.

Otherwise,
None is returned.
"""

from data.accounts import accounts


def login():
    """
    Authenticate a user.

    Returns:
        dict | None
    """

    print("\n====== LOGIN ======")

    account_number = input("Account Number: ")

    # Search for matching account
    for account in accounts:

        if account["account_number"] == account_number:

            pin = input("PIN: ")

            if pin == account["pin"]:
                print("\nLogin Successful.\n")
                return account

            print("\nIncorrect PIN.")
            return None

    print("\nAccount not found.")
    return None