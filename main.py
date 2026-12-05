
from strength_checker import PasswordStrengthChecker


def main():
    print("Password Strength Checker type q to exit")
    while True:
        password = input("Enter a password to check its strength: ")
        if password.lower() == "q":
            break
        checker = PasswordStrengthChecker(password)
        score = checker.strength_check()
        strength = checker.strengths[score]
        print(f"Password Strength: {strength}")

if __name__ == "__main__":
    main()