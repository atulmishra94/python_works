#round(14.7,1)
print('shyam')

def greet_casual():
    print("Namaste")

    greet_casual()

def greet(name):
    print(f"Hello dear {name}")   

    greet(name="Jacob")
    greet(name="Janob")

def greet(fname,lname="Bob"):
    print(f"Hello dear {fname } {lname}")  

    greet(fname="Gream")
def cal_total(price, tax, discount):
    amount= price* tax
    result= amount-discount
    return result
    print(f"The overall result is {result}")  

Res=cal_total(price=1000,tax=0.5,discount=10)
print(Res)

Res+5
print(Res)