# for statement programming
#1,print numbers from 1 to 10
for i in range (1,11,1):
    print(i)

#2,find the sum of the first N natural numbers
t=0
for n in range (1,11,1):
    t=t+n
    print (t)

#3,print the multiplication table of a number
n=3
for i in range(1,11,1):
    print(n,"x",i,"=",n*i)

#4,find the factorial of a number.
n=1
for i in range(1,5,1):
    n=n*i
    print(n)

#5,print all even numbers between 1 and 50
for i in range(1,10,1):
    if i%2==0:
        continue
    print(i)
    
m=1    
for i in range (1,51,1):
   m=m*i
   print(m)

#6,count the vowels in a string (vowels=[a,e,i,o,u])
v=['a','e','i','o','u']
name='lokeshwaran'
for i in name:
    if i in v:
        print(i)

#7,print each character of a string on a new line
name='lokeshwaran'
for i in name:
    print(i)

#8,find the sum and average of the element of a list
a=(12,13,2,4,5,67)
t_a=sum(a)
print(t_a)

#9,print the squares of number from 1 to 10
n=2
for i in range (1,5,1):
    print(n**i)

#10,reverse a string using a for loops
name_str="loki"
reverse_str=""
for chr in name_str:
    reverse_str=chr+reverse_str
    print(reverse_str)

#11,count positive and negative number in a list
a=[10,12,13,-14,40,-19,-15]
for i in a:
    if i>0:
        print('positive')
    else:
        print('negative')





    
    
