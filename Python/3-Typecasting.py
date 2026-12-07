#Typecasting = process of converting a variable from one data type to another
#              str(), int(), float(), bool()

name = "Atharva Singh"
age = 19
gpa = 8.2
is_student =  True

age = float(age)
print(age)

name = bool(name)
print(name) #if only the name variable is empty only then the returned value will be false 
            #can be used to check if a user has skipped the name part etc.