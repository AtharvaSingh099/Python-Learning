#input() = A function that prompts the user to enter data and returns the input data as a string

name = input("What is your name?: ").title()
#age = int(input("How old are you?: "))
      #Instead of typing age = int(age) which takes more lines of code use int() just before typing the input for int value.
      #It views the input as str so arithmetic operations cannot be performed so use int.
#age = age + 1    

print(f"Hello {name}!")
print("Happy Birthday!!") #No f because it is not tied to any variables.
#print(f"You are {age} years old.")

