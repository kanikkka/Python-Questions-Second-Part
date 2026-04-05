num=int(input("enter the number of elemnets"))
list1=[]
for i in range(num):
    element=int(input("enter the element"))
    list1.append(element)
    duplicate=[]
    for i in list1:
        if list1.count(i)>1:
            if i not in duplicate:
                duplicate.append(i)
                print(duplicate)


