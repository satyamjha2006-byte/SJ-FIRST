def prime_functon(a):
    flag=True
    for i in range(2,a):
        if(a%i==0):
            flag=False
            break
    return flag
n= int(input("enter first value."))
if(True==prime_functon(n)):
    print(n,"prime")
else:
    print(n,"not prime")