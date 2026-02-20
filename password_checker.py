import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("Add at least one number.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Add at least one special character.")

    # Strength classification
    if strength <= 2:
        level = "Weak"
    elif strength == 3 or strength == 4:
        level = "Medium"
    else:
        level = "Strong"

    return level, feedback


# Main program
print("🔐 Password Strength Checker")
print("--------------------------------")

password = input("Enter a password: ")

level, feedback = check_password_strength(password)

print("\n--- Password Analysis ---")
print("Password Length:", len(password))
print("Strength Level:", level)

if feedback:
    print("\nRecommendations to improve password:")
    for tip in feedback:
        print("-", tip)
else:
    print("\nExcellent! Your password follows strong security practices.")
