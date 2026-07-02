# COS 103 ATM Simulation Project – File Structure

```text
atm-project/
│
├── main.py                  # Entry point of the application
│
├── data/
│   └── accounts.py          # Stores the list of account dictionaries
│
├── modules/
│   ├── auth.py              # Login & authentication
│   ├── menu.py              # Main ATM menu
│   ├── balance.py           # Check balance
│   ├── deposit.py           # Deposit operation
│   ├── withdraw.py          # Withdraw operation
│   ├── change_pin.py        # Change PIN
│   └── utils.py             # Shared helper functions (optional)
│
├── prototype/
│   ├── session_1.py
│   ├── session_2.py
│   ├── session_3.py
│   ├── session_4.py
│   ├── session_5.py
│   ├── session_6.py
│   └── final_project.py
│
├── docs/
│   ├── Roadmap.pdf
│   ├── Session Guide.pdf
│   ├── structure.md
│   └── Resources/
│
└── README.md
```

## Responsibility of Each File

### `main.py`

* Starts the application.
* Imports every required module.
* Controls the overall program flow.

---

### `data/accounts.py`

Responsible for storing the ATM data.

Contains:

* List of accounts
* Account Number
* Account Name
* PIN
* Balance

Every module reads or updates this data.

---

### `modules/auth.py`

Responsible for:

* Account lookup
* PIN verification
* Returning the logged-in account

---

### `modules/menu.py`

Responsible for:

* Displaying the ATM menu
* Returning the user's selected option

---

### `modules/balance.py`

Responsible for:

* Displaying the current balance

---

### `modules/deposit.py`

Responsible for:

* Accepting a deposit amount
* Updating the user's balance

---

### `modules/withdraw.py`

Responsible for:

* Accepting a withdrawal amount
* Validating available balance
* Updating the balance

---

### `modules/change_pin.py`

Responsible for:

* Verifying the old PIN
* Updating the PIN

---

### `modules/utils.py` *(Optional)*

Shared helper functions such as:

* Formatting currency
* Clearing the screen
* Validating user input

---

## Tutor Allocation

### Tutor 1

* `auth.py`

### Tutor 2

* `menu.py`

### Tutor 3

* `balance.py`

### Tutor 4

* `deposit.py`

### Tutor 5

* `withdraw.py`

### Tutor 6

* `change_pin.py`

### Final Session

* Integrate everything into `main.py`
* Test the complete ATM application

---

## Application Flow

```text
main.py
    │
    ▼
auth.py
    │
    ▼
accounts.py
    │
    ▼
Login Successful
    │
    ▼
menu.py
    │
    ├──► balance.py
    ├──► deposit.py
    ├──► withdraw.py
    └──► change_pin.py
            │
            ▼
      accounts.py (updates data)
```

## Development Workflow

1. Each tutor develops their assigned module.
2. The tutor tests the module independently.
3. The updated module is merged into the project.
4. The next tutor pulls the latest project and continues.
5. At the final session, all modules are integrated and tested as one complete ATM simulation.
