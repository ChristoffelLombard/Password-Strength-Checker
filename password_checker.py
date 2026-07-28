def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/\\"

    if any(char in special_characters for char in password):
        score += 1

    return score


def get_strength(score):

    if score <= 2:
        return "Weak ❌"

    elif score <= 4:
        return "Medium ⚠️"

    else:
        return "Strong ✅"


def main():
    print("===================================")
    print("      Password Strength Checker")
    print("===================================")

    password = input("\nEnter a password: ")

    score = check_password_strength(password)
    strength = get_strength(score)

    print(f"\nPassword Strength: {strength}")
    print(f"Security Score: {score}/5")


if __name__ == "__main__":
    main()
