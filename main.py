
from strength_checker import PasswordStrengthChecker

def main():
    password = input("Enter a password to check its strength: ")
    checker = PasswordStrengthChecker(password)
    score = checker.strength_check()
    strength = checker.strengths[score]
    print(f"Password Strength: {strength}")

if __name__ == "__main__":
    main()