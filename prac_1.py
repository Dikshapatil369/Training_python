#if "hello":
 #   print("hii")
#else:
#    print("hello")
    
#if None:
 #   print("hii")
#else:
 #   print("hello")
    
#if "none":
 #   print("hii")
#else:
 #   print("hello")

#Question 1


#a=int(input("enter the percentage :"))
#if a>=40:
 #   print("pass")
#else:
 #   print("fail")


#Q 2:
"""
a=input("enter gender :")

if a == 'm':
    print("Male")
elif a == 'f':
    print("Female")

#Q3
kilo=int(input("enter kilometer"))
last_kilo=int(input("Enter the last service kilometer"))
diff=kilo-last_kilo
if diff >=10000:
    print("please service your car")
else:
    print("No service is required htis time")
"""
"""
print("hello","raj","student",sep="~")
print("hii","hello","welcome")
print("hii","hello","welcome",end=" ")
print("hii","hello","welcome",end="\n")
"""
"""
import sys
print("hello student",file=sys.stdout)

f=open("stud.txt","w")
print("Welcome to Golden batch ", file=f)
"""
"""
import time
print("Starting.......",end=" ",flush=False)
time.sleep(4)
print("Done........")
"""
#Q
"""
a=int(input("Enter price of p1"))
b=int(input("Enter price of p2"))
c=int(input("Enter price of p3"))

total=a+b+c
print("total is ",total)
if total<500:
    
    print("10 % discount",total*0.1)
    print("final price :",total-total*0.1)
else:
    print("30 % discount", total*0.3)
    print("final price is : ",total-total*0.3)
"""
"""
year=int(input(" enter the year of exprience"))
sal=int(input("enter current salary"))
if year>5:
    print("10 % percent bonus approved")
    bouns_sal=sal+sal*0.1
    print("final salary ; ",  bouns_sal)
else:
    print("no bonus approved")

if "apple">"bana":
    print("hiiii")
else:
    print("hello")
"""
#a=90
#b=91
""" diff indexing duplicte slicing mutable """
"""
l1=[1,2,3,4]
l2=[100,200,300]

l1.append(56)
print(l1)

l1.append(l2)
print(l1)

l1.extend(l2)
print(l1)
"""
""" tuple diff indexing duplicit slicing immutable"""

"""
l1=[1,2,3,4]
print(id(l1))
l1.append("hello")
print(id(l1))
"""
"""
t=(1,2,3,4,5)
print(id(t))
t=t+(12, )
print(id(t))
"""
"""
t=(12)
print(type(t))
t=(12,23,33 )
print(type(t))
"""
"""
a=[1,2,3]
b=[1,2,3]
c=a
d=b.copy()

print(a==b)
print(a==c)
print(a==d)

print(a is d)
print(a is b)
print(a is c)
print(b is d)

print(id(a))
print(id(b))
print(id(c))
print(id(d))
"""
"""
a=(1,2,3)
b=(1,2,3)
c=a

print(a==b)
print(a==c)

print(a is b)
print(a is c)

print(id(a))
print(id(b))
print(id(c))
"""
"""
l=[1,2,3,4,5,"hello",89.9,True]
print(l[0:-1:2])
print(l[0:5])
print(l[3:6])
print(l[4])
print(l[6])
print(l)
print(type(l))
print(id(l))
print(len(l))
"""
"""
if 2 < 5 > 10 :
    print("hii")
else:
    print("byeee")
"""


             

















































































