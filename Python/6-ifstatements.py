#Do some code only if some condition is true 
#                  Else do something else

#number guessing 
secret_num = 10
guess = int(input("What is your guess?: "))
difference = abs(guess - secret_num)
if  difference == 1:
    print("You are very close to the secret number")
elif difference <=3:
    print("You are close to the secret number")
elif guess == secret_num:
    print("Congratulations you guessed the secret number!")
else:
    print("You are not close to the sercet number")