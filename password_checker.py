import math
import re

def calculate_entropy(password):
    """
    Calculates the Shannon entropy of a password.
    Entropy measures the unpredictability of the password.
    """
    if not password:
        return 0
    
    # Define the character set size based on characters used
    character_set = 0
    if re.search(r'[a-z]', password): character_set += 26
    if re.search(r'[A-Z]', password): character_set += 26
    if re.search(r'[0-9]', password): character_set += 10
    if re.search(r'[^a-zA-Z0-9]', password): character_set += 32
    
    # Formula: E = L * log2(R)
    # L = Password Length, R = Character Pool Size
    entropy = len(password) * math.log2(character_set)
    return entropy

def check_strength(entropy):
    if entropy < 28:
        return "Very Weak (Easy to brute-force)"
    elif 28 <= entropy < 36:
        return "Weak (Predictable)"
    elif 36 <= entropy < 60:
        return "Medium (Reasonable for non-sensitive accounts)"
    elif 60 <= entropy < 128:
        return "Strong (Safe for most uses)"
    else:
        return "Very Strong (Excellent)"

def main():
    print("--- Cybersecurity Tool: Password Entropy Checker ---")
    pwd = input("Enter a password to test: ")
    
    entropy = calculate_entropy(pwd)
    strength = check_strength(entropy)
    
    print(f"\nResults for: {pwd}")
    print(f"Entropy: {entropy:.2f} bits")
    print(f"Strength Score: {strength}")
    
    print("\nSecurity Tip: Use phrases, symbols, and avoid common words.")

if __name__ == "__main__":
    main()
