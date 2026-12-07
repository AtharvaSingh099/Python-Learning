# Conditional expression = A one line shortcut for if-else statement (ternary operator)
#                          Print or assign one of two values based on a condition
#                          X if condition else Y
num = 6
a = 16
b = 9
age = 29
access_role = "Admin" 
access_level = "Full Access" if access_role == "Admin" else "Limited Access"

#print("Positive" if num > 0 else "Negative")
#result = "EVEN" if num % 2 == 0 else "ODD"

print(access_level)
