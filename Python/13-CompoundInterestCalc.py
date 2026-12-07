# Compound Interest Calculator

principle = 0
rate = 0 
time = 0

while principle <= 0:
    principle = float(input("Enter the principle amount: "))
    if principle <= 0:
        print("Principle cannot be negative or zero")

while rate <= 0:
    rate = float(input("Enter the interest rate: "))
    if rate <= 0:
        print("rate of interest cannot be negative or zero")

while time <= 0:
    time = int(input("Enter the amount of time: "))
    if time <= 0:
        print("Time cannot be negative or zero")

total = principle * pow((1+ rate / 100), time)
print(f"Balance after {time} year/s: ${total:.2f}")