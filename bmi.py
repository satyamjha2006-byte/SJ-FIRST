hieght=eval(input("enter any integer:"))
weight=eval(input("enter any integer"))
BMI=weight/hieght**2
if BMI<=18.5:
    print("You are Underweight,please eat more nutritious food")
elif BMI<=24.9:
    print("you are normal, keep up the good work!")
elif BMI<=29.9:
    print("You are Overweight,try exercising daily")
else:
    print("You are Obese, you must take care of your health")
