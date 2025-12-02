count=0
list=[]
for i in range(5):
    value=input("enter value")
    list.append(value)
for i in list:
    print(i)
    for char in i:
        print(char)
    count+=1
    print("num of character:",count)