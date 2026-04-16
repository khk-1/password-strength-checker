import re

def check_password_strength(password):
    score = 0

    # الطول
    if len(password) >= 8:
        score += 1

    # حروف كبيرة
    if re.search(r"[A-Z]", password):
        score += 1

    # حروف صغيرة
    if re.search(r"[a-z]", password):
        score += 1

    # أرقام
    if re.search(r"[0-9]", password):
        score += 1

    # رموز
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # التقييم
    if score <= 2:
        return "Weak ❌"
    elif score == 3 or score == 4:
        return "Medium ⚠️"
    else:
        return "Strong ✅"


# تشغيل البرنامج
password = input("Enter your password: ")
result = check_password_strength(password)

print(f"Password Strength: {result}")
