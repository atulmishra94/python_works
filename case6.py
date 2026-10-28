#dictionaries
flights= [1,2,3,4]
cost= [100,200,300,400]
duration=[3,4,5,6]

flights_new={"a":1, 'b':2, "c":3}
flights_new1=flights_new.copy()
print(flights_new['a'])
print(flights_new["b"])
flight= {'number':1, 'cost':100, 'duration':3}
flights=[{'number':1, 'cost':100, 'duration':3}]
flight_1= flights[0]
print(flight['number'])
print(flights[0]['number'])
print(flights[0]['cost'])

print(flights_new1)
flights_new1.clear()
print(flights_new1)

