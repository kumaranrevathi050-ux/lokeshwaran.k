#for loop nested
for row in range(1,5):
    
    for colum in range(1,5):
        print("$",end=' ')
    print()

#patten
for row in range(1,5):
    for colum in range(row):
        print("*",end=' ')
    print()
 
\\\for colum in range(1,5,1):
    for row in range(5,0,-1):
        print("&"*row,end="")
        break
    print("*"*colum)
    print()
for colum in range(5,0,-1):
       print(colum,end='')///

n=0
for row in range(1,5):
    for colum in range(row):
        n+=1
        print(n,end=' ')
    print()    

n=96
for row in range(1,5):
    for colum in range(row):
        n+=1
        print(chr(n),end=' ')
    print()
    
s="lokesh"
m=0
for row in range(1,4):
    for colum in range(row):
        print(s[m],end=' ')
        m+=1
    print()

for row in range(1,9):
    for colum in range(1,9):
        if row==1 or row==8:
            print("*",end=' ')
        elif row+colum==9:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print()        


for row in range(1,7):
    for colum in range(1,7):
        if row+colum==7 or row==colum:
            print("*",end=' ')
        else:
            print(" ",end=' ')
    print()        
























    
