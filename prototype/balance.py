"""
===========================================
COS 103 ATM PROJECT
Session 3 - Check Balance (balance.py)
===========================================

Objective:
    Display the user's account balance.

Python Concepts:
    - Functions
    - Dictionaries
    - Parameters

Description:
    This module displays the current
    balance of the logged-in user.

It receives the user's account
(dictionary) as a parameter.
"""


def check_balance(account):
    """
    Display the current account balance.

    Parameters:
        account (dict): The logged-in user's account.
    """

    print("\n========== ACCOUNT BALANCE ==========")
    print(f"Account Name : {account['name']}")
    print(f"Balance      : ₦{account['balance']:,}")