# Validate user input exercise
# 1. Username is no more than 12 characters
# 2. Username must not contain any spaces
# 3. Username must not contain any numbers

username = input("Enter a username: ")
if not username:
    print("Username cannot be empty")
elif len(username) > 12:
    print("Your username can't be more than 12 characters long")
elif not username.find(" ") == -1:
    print("Your username must not contain any spaces")
elif not username.isalpha():
    print("Your username must not contain any numbers")
else:
    print(f"Welcome {username}")