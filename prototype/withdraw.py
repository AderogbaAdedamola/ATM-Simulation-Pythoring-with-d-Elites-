"""
===========================================
COS 103 ATM PROJECT
Session 5 - Withdraw (withdraw.py)
===========================================

Objective:
    Withdraw money from an account.

Python Concepts:
    - Functions
    - Parameters
    - Arithmetic Operators
    - Comparison Operators
    - if statements

Description:
    This module allows users to withdraw
    money from their account while
    ensuring they have sufficient funds.
"""


def withdraw(account):
    """
    Withdraw money from the user's account.

    Parameters:
        account (dict): The logged-in user's account.
    """

    print("\n========== WITHDRAW ==========")

    amount = float(input("Enter amount to withdraw: ₦"))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if amount > account["balance"]:
        print("\nInsufficient Balance.")
        return

    account["balance"] -= amount

    print("\nWithdrawal Successful!")
    print(f"Remaining Balance: ₦{account['balance']:,}")