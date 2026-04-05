num=int(input("enter the number of elements"))
arr=[]
for i in range(num):
    arr.append(int(input("enter the element")))
non_zero=[]
zero=[]
for i in arr:
    if i==0:
        zero.append(i)
    else:
        non_zero.append(i)
result=non_zero+zero
print(result)

                    