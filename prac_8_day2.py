"""
#aninymouse function --> lambda function
sqr =lambda x:x*x
#print(sqr(5))
#print(type(sqr))
#print((lambda x: x**2)(5))
#even =list(lambda l:l if l%2==0 else 0 for l in range(1,11))# error
#print(even)

def fun (x):
    if x%2==0:
        return x
l=list(range(1,11))
a=list(filter(fun,l))
#print(a)

l=list(range(1,11))
x=list(filter(lambda x:x%2==0,1))
print(x)
x=list(filter(lambda x:x%2!=0,1))
print(x)

l=["5","4","3"]
#print(l)
l1=[]
for i in l:
    x=lambda i:int(i)
    l1.append(x(i))
#print(l1)
    
l=["5","4","3"]
#print(l)
l1=[]
for i in l:
    
    l1.append((lambda i:int(i))(i))
    
#print(l1)

#print((lambda x:x**2)(20))
#print((lambda x:True if x%2==0 else false)(20))
#min max using lambda
x=lambda a,b:a if a>b else b
#print(x(23,45))

x=lambda no1:[i**2 for i in range(1,11)]
#print(x(10))

x=lambda no1:[i+1 for i in range(1,11)]
#print(x(10))

"""

# fibonacci
no = int(input("Enter number : "))
a, b = 0, 1
print("Fibonacci Series:")
for i in range(no):
   print(a, end=" ")
   a, b = b, a + b

#armstrong 
no=int(input("enter number:"))
sum1=0
temp=no
while temp >0:
  digit=temp%10
  sum1+=digit**3
  temp//=10
if no==sum1:
  print(no, "is armstrong")
else:
  print(no, "is not armstrong")

#merge two lists 
l1 = [2, 1, 3]
l2 = [4, 6, 8]
merged_list = []
for i in l1:
  merged_list.append(i)
for j in l2:
  merged_list.append(j)
print("Merged List:", merged_list)

#armstrong no in range
lower = int(input("Enter range: "))
upper = int(input("Enter range: "))
print("Armstrong numbers ", lower, "and", upper)
for no in range(lower, upper + 1):
  sum1 = 0
  temp = no
  while temp > 0:
    digit = temp % 10
    sum1 += digit ** 3
    temp //= 10
  if no == sum1:
    print(no)
















