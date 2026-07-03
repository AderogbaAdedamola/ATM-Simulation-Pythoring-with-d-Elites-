"""
===========================================
COS 103 ATM PROJECT
Session 4 - Deposit (deposit.py)
===========================================

Objective:
    Deposit money into an account.

Python Concepts:
    - Functions
    - Parameters
    - Variables
    - Arithmetic Operators
    - Type Conversion

Description:
    This module allows users to deposit
    money into their account.
"""


def deposit(account):
    """
    Deposit money into the user's account.

    Parameters:
        account (dict): The logged-in user's account.
    """

    print("\n========== DEPOSIT ==========")

    amount = float(input("Enter amount to deposit: ₦"))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    account["balance"] += amount

    print("\nDeposit Successful!")
    print(f"New Balance: ₦{account['balance']:,}")