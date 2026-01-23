# input flat your rant


rant = int(input("enter rant of room/flat = "))
food = int(input("enter total amount of groceries = "))
electricty = int(input("electricty spent in flat = "))
ele_per_unit = int(input("per unit price = "))
living_person = int(input("total person in room = "))

total_bil = ele_per_unit * electricty
per_person_rant =( rant + food + total_bil) // living_person 
 
print("per_person_amount =", per_person_rant)