# logical operators = evaluate multiple conditions (and, or, not)
#                or = atleast one condition must be true
#               and = both conditions must be true 
#               not = inverts the condition (not True, not False)
              #OR
#temp = 9
#is_raining = True

#if temp > 35 or temp < 0 or is_raining:
    #print("The outdoor event is cancelled")
#else:
    #print("The outdoor event is still scheduled")

              #AND
#temp = 35
#is_sunny = True

#if temp >=35 and is_sunny:
    #print("It is HOT outside")
    #print("It is SUNNY")
#elif temp <=0 and is_sunny:
 #     print("It is COLD outside")
  #    print("It is SUNNY")
#elif 0 < temp < 35 and is_sunny:
 #    print("It is WARM outside")
  #   print("It is SUNNY")

          #NOT
temp = 0
is_sunny = False

if temp >=35 and not is_sunny:
    print("It is HOT outside")
    print("It is SUNNY")
elif temp <=0 and not is_sunny:
     print("It is COLD outside")
     print("It is SUNNY")
elif 0 < temp < 35 and not is_sunny:
     print("It is WARM outside")
     print("It is SUNNY")
