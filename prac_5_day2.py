"""2
no=10
"hiii" if no>20 else "hello"
print("hii" if no>20 else "hello")
"""
"""
no=int(input("enter number"))
while no>0:
    a=no%10
    no=no//10
    print(a,end="")
"""
"""
no=123
rev=0
while no>0:
    ld=no%10
    rev=rev*10+ld
    no=no//10
print(rev)
"""
"""
no=123
rev=int(str(no)[::-1])
print(rev)
"""
"""
#range of prime no and sum of it
no=int(input("enter number"))

if no>1:
    for i in range(2, no):
        if no%i==0:
            print("not prime")
            break;
    else:
       print("no is prime")
"""
"""
l=[1,2,3,4,5]
for i in l:
    print(i , end=" ")
"""
"""
l=[1,2,3,4,5]
for i in range (len(l)):
    print(l[i],end=" ")
else:
    print("hii")
"""
"""
l=[12,45,32,78,13,4]
for i in range(0,len(l)):
    if l[i] > l[i+1]:
        lar=l[i]
        l[i]=l[i+1]
        l[i+1]=lar
print(lar)
"""
"""
l=[12,45,32,78,13,4]
small=min(l)
largest=max(l)
print(small, " ", largest)
"""
"""
l=[12,45,32,78,13,4]
s=0
for i in l:
    s=s+i
print(s)

n=[]
for i in l:
    if i not in n:
       n.append(i)
    else:
        print(i)
else:
    print(n)
"""
"""
l=[2,5,4,8,76,3,21,23]
for i in range(len(l)):
    for j in range(0,len(l)-1):
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
print(l)
print(l[-2])
#merge two sorted list
"""
"""
cube=[1,2,3,4,5,6,7,8,9,10]
#c=[x**3 for x in cube]
#print(c)
print(c:=[x**3 for x in range (1,16)])
print(c:=[x**2 for x in range (1,16)])
"""
"""
c=[]
for i in cube:
    c.append(i*3)
print(c)
"""
"""
l=[]
for i in range(1,16):
    if i%2==0:
        l.append(i)
print(l)

print(l:=[i for i in range(1,16) if i%2==0])
print(l:=[i for i in range(1,16) if i%2!=0])
"""
print(l:=[i**2 if i%2==0 else i**3 for i in range(1,16)])

import math
print(l:=[i if i%2==0 else math.factorial(i) for i in range(1,11)])
"""
for i in range(1,11):
    if i%2==0 :
"""     











































































            
    
    
    

