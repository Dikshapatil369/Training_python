
#question 39 :
n=int(input("enter number : "))
c=0
start=1
last=n
while start <= last:
    print(start,end=" ")
    c+=1
    if c < n:
        print(last , end=" ")
        c+=1
    start+=1
    last-=1

# question 40
i=1
n=10
while i<=n:
    series =i*i
    if i % 2 ==0:
        print(-series,end=" ")
    else:
        print(series,end=" ")
    i+=1
    

#question 41 :
t=0
no=int(input("enter no "))
while no !=100:
    t+=no
    no=int(input("enter no"))
print("total of no's is ",t)


#question 42 :
no=int(input("enter number "))
i=1
print("factors ",no,"are ",end=" ")
while i<=no:
    if no%i==0:
        print(i,end=" ")
    i+=1
