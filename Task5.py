import random
import string
import datetime

def generate_password(length=12, use_symbols=True):
    # Basic character sets
    letters = string.ascii_letters   # a-z + A-Z
    digits = string.digits           # 0-9
    symbols = string.punctuation     # !@#$%^&* etc.
    
    # Build character pool
    characters = letters + digits
    if use_symbols:
        characters += symbols
    
    # Generate random password
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password

# Example usage
print("Password without symbols:", generate_password(10, use_symbols=False))
print("Password with symbols:", generate_password(14, use_symbols=True))

# Bonus: Add today's date at the end
today = datetime.date.today()
print("Password with date:", generate_password(8) + str(today.year))
