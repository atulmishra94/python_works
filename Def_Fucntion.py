def calculate_margin(revenue :float, expense: float) -> float:
    profit= revenue-expense
    margin= profit*100/expense
    return margin

res= calculate_margin(34,21)
print(res)


def total_exp(exp1, exp2):
    return exp1+exp2
res1=total_exp(36,78)
#print(res1)

def cal_total(*args):
    return sum(args)
res2=cal_total(4,5,9,10,345)
print(res2)

def cal_tot(rent, food):
    return rent+food
res3= cal_tot(rent=1500, food=2500)
print(res3)


def total_exp(**nArgs):
    total=0
    for key, value in nArgs.items():
        total+= value
    return total
res4=total_exp(rent=4000, phone=2000)
print(res4)


    


