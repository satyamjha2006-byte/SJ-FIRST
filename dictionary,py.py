temperatures = {"Hyrderabad": 27, "Chennai" : 32, "Mumbai" : 40, 'Delhi' : 32,}
print(temperatures)
temperatures['Chennai']=46.876
print(temperatures)
temperatures[1]=383
print(temperatures)
print(temperatures[1])
print(temperatures.get('Delhi', 'IT IS NOT PRESENT IN DICTIONARY'))