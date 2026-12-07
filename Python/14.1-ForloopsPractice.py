# 1. Even nos till 50

#for x in range(1, 51,):
 #   if x % 2 == 0:
  #      print(x)


# 2. sum of numbers from 1 to 100
#total = 0
#for x in range(1,101):
 #  total = total + x
#print(total)
    
    



# 3. Multiplication Table of any number
#num = int(input("Enter a number: "))

#for x in range(1,11):
 #   print(f"{num} x {x} = {num * x}")

count = 0
for x in range(1, 101):
    if x % 2 == 0:
        count = count + 1
        print(count)