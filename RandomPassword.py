import random
import string
def generate_random_password(length=12):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    password_chars= [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits)
    ]
    all_chars = lowercase + uppercase + digits
    password_chars += random.choices(all_chars, k=length - 3)
    random.shuffle(password_chars)
    return ''.join(password_chars)
print("Generated Password:", generate_random_password(12))