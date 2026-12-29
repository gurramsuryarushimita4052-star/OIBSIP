# Advanced Random Password Generator

## Oasis Infobyte AICTE SIP – Python Programming Internship

### Project Overview

The Advanced Random Password Generator is a Python desktop application that generates random and secure passwords based on user-selected preferences.

The application provides customizable password generation with uppercase letters, lowercase letters, numbers and special symbols.

## Features

- Generate random passwords between 8 and 64 characters.
- Include uppercase letters (A–Z).
- Include lowercase letters (a–z).
- Include numbers (0–9).
- Include special symbols.
- Exclude ambiguous characters such as 0, O, 1, l and I.
- Display a password strength indicator.
- Copy generated passwords to the clipboard.
- Maintain a history of the last five generated passwords.
- User-friendly graphical interface.
- Secure random generation using Python's `secrets` module.

## Technologies Used

- Python 3.14.3
- Tkinter
- Secrets
- String
- Random
- Messagebox

## Project Structure

```text
Python-Task3-PasswordGenerator/
│
├── main.py
├── README.md
│
└── screenshots/
    ├── 01_password_generator.png
    ├── 02_password_options.png
    └── 03_password_history.png
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/gurramsuryarushimita4052-star/OIBSIP.git
```

### 2. Navigate to the Project Folder

```bash
cd OIBSIP/Python-Task3-PasswordGenerator
```

### 3. Run the Application

```bash
python main.py
```

No external Python packages are required. Tkinter and the other modules used are included with standard Python installations.

## How to Use

1. Launch the application.
2. Select the required password length.
3. Choose the character types.
4. Enable or disable the ambiguous character option.
5. Click Generate Password.
6. View the generated password and strength indicator.
7. Click Copy Password to copy it.
8. View recently generated passwords in the history section.

## Security

The application uses Python's `secrets` module for cryptographically strong random password generation.

The generated password history is maintained only during the current application session and is not permanently stored.

The strength indicator is a basic heuristic based on password length and selected character categories.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python GUI development.
- Secure random password generation.
- Working with Python standard libraries.
- Event handling in Tkinter.
- Clipboard operations.
- Input validation and error handling.
- Building user-friendly desktop applications.

## Internship Details

- **Organization:** Oasis Infobyte
- **Program:** AICTE Student Internship Program
- **Domain:** Python Programming
- **Task:** Task 3 – Advanced Random Password Generator
- **Intern:** Gurram Surya Rushimita

## Author

**Gurram Surya Rushimita**

GitHub: https://github.com/gurramsuryarushimita4052-star

Repository: OIBSIP