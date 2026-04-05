num=int(input("enter the number in list"))
list1=[]
for i in range(num):
    element=int(input("enter the element"))
    list1.append(element)
    target=int(input("enter the target"))
    pair=[]
    for i in list1:
        if target-i in list1:
            if i not in pair and target-i not in pair:
                pair.append(i)
                pair.append(target-i)
                print(pair)