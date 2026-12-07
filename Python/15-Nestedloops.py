row = int(input("Enter the number of rows: "))
column = int(input("Enter the number of columns: "))
symbol = input("Enter any symbol of your choice: ")

for x in range(row):
  for y in range(column):
    print(symbol, end="") 
  print()