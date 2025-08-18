def calculate_factorial(number):
    fact = 1
    num=number
    #print(num)
    for i in range(1,num+1):
        fact = int(fact) * i
        #print(fact)
    return fact

res =calculate_factorial(5)
print(res)