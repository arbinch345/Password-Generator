# 🔐 Password Generator

A simple command-line Password Generator built with Python.
This project allows users to generate secure passwords with customizable options such as uppercase letters, digits, and special symbols. It also checks password strength and stores generated passwords in a history file.

## 📌 Features

* Generate one or multiple passwords
* Custom password length
* Option to include:

  * Uppercase letters
  * Numbers
  * Symbols
* Password strength checker
* Save generated passwords to a file
* Simple menu-driven CLI interface

## 📂 Project Structure

```bash
password-generator/
│
├── password_generator.py
├── password_history.txt
└── README.md
```

### Example

```bash
How many passwords to generate?: 3
Password length: 12
Include uppercase? (y/n): y
Include digits? (y/n): y
Include symbols? (y/n): y
```

### Sample Output

```bash
Generated password:
1. Ab#92ks!LpQ1 --> The password is strong!
2. 9x@Lm2Qw#Rt8 --> The password is strong!
3. kL9@xP2!sDf1 --> The password is strong!
```

Generated passwords are automatically saved to:

```bash
password_history.txt
```

---

## 🔍 Password Strength Rules

| Strength | Conditions                                         |
| -------- | -------------------------------------------------- |
| Weak     | Less than 8 characters or only one character type  |
| Medium   | Less than 12 characters or two character types     |
| Strong   | 12+ characters with uppercase, digits, and symbols |

