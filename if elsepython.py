units = int(input("Enter the number of units consumed: "))


total_amount = 0


if units <= 100:
    
    total_amount = units * 5
elif units <= 200:
    
    total_amount = (100 * 5) + ((units - 100) * 7)
else:
    
    total_amount = (100 * 5) + (100 * 7) + (units-200)*10
print("Total amount to be paid: Rs", total_amount)

