#  format specifiers = {value:flags} format a value based on what flags are inserted

price1 = 3000.1416
price2 = -9870.65
price3 = 1255.34

print(f"Price 1 is {price1:,}")
print(f"Price 2 is {price2:+,.2f}")
print(f"Price 3 is {price3:+,.2f}")