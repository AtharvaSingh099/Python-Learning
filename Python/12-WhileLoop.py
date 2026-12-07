# Execute some code WHILE some condition remains true

#name = input("Enter your name: ")

#while name == "":
 #   print("You did not enter your name, please do so!")
 #   name = input("Enter your name: ")
#print(f"Hello {name}!")

#age = int(input("Enter your age: "))

#while age <= 0:
 #   print("You entered an invalid age!")
 #   age = int(input("Enter your age: "))
#print(f"You are {age} years old!!")

#food = input("Enter a food you like (press q to quit): ")
#while not food == "q":
 #   print(f"You like {food}!")
  #  food = input("Enter another food you like (press q to quit): ")
#print("You exited the loop.")

num = int(input("Enter a number between 1-10: "))
while num < 1 or num > 10:
    print(f"{num} is invalid.")
    num = int(input("Enter a number between 1-10: "))
print(f"{num} is your number.")