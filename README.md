# COS 103 ATM Simulation Project

A collaborative Python project designed to help COS 103 students learn by building a simple ATM simulation step by step. Each tutor is responsible for a specific feature, while students build their own version alongside the live sessions.

---

# Project Objective

The goal of this project is to teach students how to apply Python concepts to solve real-world problems rather than simply providing a completed solution.

By the end of the sessions, students should be able to:

* Understand the thought process behind building an application.
* Apply core Python concepts in a practical project.
* Build a functional ATM simulation independently.

---

# Project Structure

```
atm-project/
│
├── main.py
├── data/
├── modules/
├── docs/
└── README.md
```

---

# Tutor Responsibilities

Each tutor is responsible for:

* Preparing for their assigned session.
* Explaining the Python concepts used.
* Building their assigned feature live.
* Allowing students to build their own implementation.
* Testing their feature before submitting it.
* Keeping code clean and readable.
* Handing over the updated project to the next tutor.

> **Important:** Never provide students with the complete solution. The goal is to guide them through the development process.

---

# Collaboration Workflow

Every tutor works on **their own Git branch**.

Example branches:

```
login-feature
menu-feature
balance-feature
deposit-feature
withdraw-feature
change-pin-feature
```

Once a feature is completed:

1. Test your code.
2. Commit your changes.
3. Push your branch.
4. Open a Pull Request.
5. Wait for review before merging into `main`.

---

# Getting Started

## Clone the repository

```bash
git clone <https://github.com/AderogbaAdedamola/ATM-Simulation-Pythoring-with-d-Elites-.git>
```

<!-- Move into the project folder:

```bash
cd atm-project
``` -->

---

## Create your feature branch

```bash
git checkout -b your-feature-name
```

Example:

```bash
git checkout -b deposit-feature
```

---

## After completing your work

Stage your changes:

```bash
git add .
```

Commit:

```bash
git commit -m "Implemented deposit feature"
```

Push your branch:

```bash
git push origin deposit-feature
```

Then create a Pull Request.

---

# Coding Guidelines

* Write simple and readable code.
* Use meaningful variable names.
* Keep functions focused on a single task.
* Add comments only where they improve understanding.
* Test your feature before submitting.
* Follow the existing project structure.
* Avoid modifying another tutor's module unless necessary.

---

# Teaching Guidelines

Every session should follow this flow:

1. Explain the problem.
2. Introduce the Python concept(s).
3. Build the feature step by step.
4. Allow students to implement it.
5. Answer questions.
6. Hand over the updated project.

---

# Branch Naming Convention

Use descriptive branch names.

Examples:

```
login-feature
menu-feature
balance-feature
deposit-feature
withdraw-feature
change-pin-feature
```

---

# Commit Message Examples

Good commit messages:

```
Added login authentication
Implemented deposit function
Created ATM menu
Added balance checking
Fixed withdrawal validation
```

---

# Goal

This project is not just about completing an assignment.

It is about learning how to break down a problem, collaborate as a team, and build software one feature at a time.
