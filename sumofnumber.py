def sumofnumber(num):
    sum=0
    while num>0:
        lastdigit=num%10
        sum=sum+lastdigit
        num=num//10
    return sum
num=int(input("enter the number"))
result=sumofnumber(num)
print(result)

    
