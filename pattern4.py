num=int(input("enter the number of rows"))
for i in range(1,num+1): #for outer loop for rows
    for j in range(1,num-i+1): #for inner loop for spaces
        print(" ",end="") # spaces
        for k in range(1,i+1): #for inner loop for stars
            print("*",end="") #stars

        print() #print


