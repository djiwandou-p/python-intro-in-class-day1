password = "abc"

if len(password) >= 12:
    strength = "Strong"
elif len(password) >= 8:
    strength = "Medium"
else:
    strength = "Weak"

print(f"Password strength: {strength}")