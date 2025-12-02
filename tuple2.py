data=input()
list1=data.split(",")

index=int(input())
value=int(input())
if 0<=index<=len(list1):
    list1[index]=value
    print(tuple(list1))
else:
    print("enter valid index")
