# collection = single "variable" used to store multiple values.
# List = [] ordered and changeable. Duplicates OK
# Set = {} unordered and immutable, but Add/Remove OK, NO Duplicates
# Tuples = () ordered and unchangeable. DUplicates OK, Faster
# print(help(weapons)) for more info about the dir.
weapons = ["ak", "m4", "panzer", "mk-14", "slr"]
#print(dir(weapons))
#print(help(weapons))
#print(len(weapons))
#print("ak" in weapons)
#weapons[0] = "awp"
#weapons.append("awp")
#weapons.remove("ak")
#weapons.insert(0, "awp")
#weapons.sort()
#weapons.reverse()
#weapons.clear()
#print(weapons.index("slr"))
#print(weapons)
#for weapon in weapons:
 #   print(weapon)
 
 # sets
#fruits = {"apple", "orange", "banana", "coconut"}
#fruits.add("pineapple")
#fruits.remove("apple")
#fruits.pop() random element gets popped
#fruits.clear()
#print(fruits)
#print(fruits[0])

fruits = ("apple", "orange", "banana", "coconut")
print(dir(fruits))
#print(fruits.index("apple"))
#print(fruits.count("coconut"))