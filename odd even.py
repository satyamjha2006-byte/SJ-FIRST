count_even=0
count_odd=0
for x in range(1,20):
    if(x%2==0):
        print(x)
        count_even+=1
    else:
        print("odd num:", x)
        count_odd+=1
print("Total even num are", count_even)
print("total odd num are:", count_odd)
