import random
import string

# User Input
length = int(input("Enter the desired password length: "))

# Characters used in password
characters = string.ascii_letters + string.digits + string.punctuation

# Generate Password
password = ""

for i in range(length):
    password += random.choice(characters)

# Display Password
print("\nGenerated Password:")
print(password)