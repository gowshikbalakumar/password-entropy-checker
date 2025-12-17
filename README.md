# Password Entropy & Complexity Checker

A Python-based security tool that evaluates password strength using **Information Theory**. Unlike basic checkers that only look at length, this tool calculates the **Shannon Entropy** to determine how difficult a password is to crack via brute-force.

## How it Works
The script calculates entropy using the formula:
$$E = L \times \log_2(R)$$

Where:
- **E**: Entropy in bits.
- **L**: Length of the password.
- **R**: Size of the character pool (lowercase, uppercase, numbers, symbols).

## Features
- Detects character variety (Regex-based).
- Calculates real-time entropy bits.
- Provides security classifications from "Very Weak" to "Very Strong."

## Usage
1. Clone this repo.
2. Run `python password_checker.py`.
3. Enter a password to see the analysis.

## Security Disclaimer
This tool is for educational purposes. Never enter your actual sensitive passwords into third-party scripts.
