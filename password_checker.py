password = input("Enter your Password: ")
score = 0

suggestions = []

if len(password) >= 8:
    score += 1
else:
    suggestions.append("use at least 8 characters")

has_number = False

for character in password:
    if character.isdigit():
        has_number = True
        break

if has_number:
    score += 1
else:
    suggestions.append("Add at least one number")

symbols = "!@#$%^&*()_+-={}|[]\:;'<>?,./"

has_symbols = False

for character in password:
    if character in symbols:
        has_symbols = True
        break
if has_symbols:
    score += 1
else:
    suggestions.append("Add at least one symbol")

has_upper = False

for character in password:
    if character.isupper():
        has_upper = True
        break
if has_upper:
    score += 1
else:
    suggestions.append("Add at least one uppercase")

if score <= 1:
    strength = "Weak"
elif score == 2:
    strength = "Medium"
else:
    strength = "Strong"

print("Password strength:", strength)

if suggestions:
    print("\nsuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)
