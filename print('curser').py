
# Online Python - IDE, Editor, Compiler, Interpreter

def sum(a, b):
    return (a + b)

a = int(input('Enter 1st number: '))
b = int(input('Enter 2nd number: '))

print(f'Sum of {a} and {b} is {sum(a, b)}')
#console.log()

x=2 
y=7
c= x+y
print(c)
print (x)

items=3
price_per_item=12
print(f"Total_price Rs {items* price_per_item}.")
print("bnm", x,y)
for i in range(0,10):
    print("dfg", i)
    print('dfg', i+2)
#function declaration
def sum_check(a=3,b=8):
    c= a+b
    print(c)
    return c
#function calling
sum_check(4,8)
d= sum_check()
print(d)

e=0
def sum_check(p=1, q=5):
    m= p+q
    print('d1, ',m)
    
sum_check()
print('d2, ',m)