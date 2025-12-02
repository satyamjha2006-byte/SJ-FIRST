count=0
for i in range(1,201):
    if i%3==0 or i%5==0 and i%30!=0:
        print(i)
        count+=1
print(count)
