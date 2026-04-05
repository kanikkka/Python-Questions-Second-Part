num=int(input("enter the number in list"))
list1=[]
for i in range(num):
    element=int(input("enter the elemnt"))
    list1.append(element)
last=list1[-1] #-1 means list last element
rotatelist=[last]+list1[:-1] #bake element lena last ko chor ek
print(rotatelist) #print the list