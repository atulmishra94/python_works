print(5)
round(1.58890,2)
print('Hello"')
print("45Jee")
for i in range(7):
    print(i)

my_number = 3.14159
my_number = round(my_number, 2)  
print(my_number)
ex=[7,9,45]
ex1=sum(ex)
print(ex1)
ex2=max(ex)
print(ex2)
ex3=list(enumerate(ex))
print(ex3)

list1=[2,3,5]
list2=['a','b','c','d']
x=list(zip(list1,list2))
print(x)
list2=['a','b','c','d']
res= list2.index('c')
print(res)
res= len(list1)
print(res)
my_dict= {"name":"yogd", "Age":24, "Hob":"pLAY"}
REST1= my_dict.get("Age")
print(REST1)
my_str1= "Hello World!"
index= my_str1.find("r")
print(index)
count=my_str1.count('l')
print(count)
my_list= print(list(my_dict.keys()))
print(my_list)
my_list1=print(list(my_dict.values()))
print(my_list1)
my_list2=print(list(my_dict.items()))
print(my_list2)
list5=[4,7,2,9,30,22,67,8,4,28,22]
sorted_list= sorted(list5)
print(sorted_list)
sorted_list.append(100)
print(sorted_list)
my_dict.update({"Age": 37, "gender": "Male"})
print(my_dict)
my_str2= "Hey you, whats up"
actual= my_str2.replace(  "you", "few"  )
print(actual)
list5.extend([2,8,0,134])
print(list5)
list5.insert(0,67)
print(list5)
my_dict.update({"Age": 37, "gender": "Male"})
#my_dict.setdefault( 'Age': 50)
print(my_dict)
str1= "You  are a Jack"
upper=str1.upper()
print(upper)
lower=str1.lower()
print(lower)
spl=str1.split(" ")
print(spl)
new_str="*".join(str1)
print(new_str)
new_str7=str1.join('123')
print(new_str7)
