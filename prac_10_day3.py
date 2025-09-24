i=1
while i<=7:
    if i==5:
        i+=1
        continue
    #print(i,end=" ")
    i+=1
for i in range(1,8):
    if i==5:
        continue
    #print(i,end=" ")

#math and while

l=["apple","bananasss","mango","pinapple","app"]
#print(list(filter(lambda x:x[0]in'aA',l)))
#example [-1]aeiou

l=[1,2,-3,-4,-5,3,4,5,6,-8]
#print(list(filter(lambda x:x,l)))

l=["apple","bananasss","mango","pinapple","app"]
c=0

def fun(x):
    if x in "aeiouAEIOU":
        c+=1
        if count >=2:
            return x
data=list(filter(fun,l))
#print(data)

#sum
l=[1,2,3,4,5,6]
#print(sum(l))

l=["apple","bananasss","mango","pinapple","app"]
#print(list(filter(lambda x:(sum(l for i in x if i in "aeiou"))>=2,l)))


l=["hello world","python 3 ","abc123","nodigit"]
#data=list(filter(lambda x:any(i.isdigit()),l))


y=[True , False , True]
#print(all(y))
#print(any(y))

l=[153,407,371,200,123]
data=list(filter(lambda x:x==sum(int(i)**3 for i in str(x)),l))
print(data)
 
data=list(filter(lambda x:x==sum(int(i)**3 for i in str(x)),range(1,1001)))
print(data)
 
#prime no 1 to 50 using lambda and filter
emp=[{"name":"a","sal":10000},{"name":"b","sal":10000},{"name":"c","sal":10000}]
#print(list(filter(lambda x:x['sal']>=15000,emp)))


l=[[1,2,3],[1,2],[1],[1,2,3,4],[]]
#print(list(filter(lambda x:len(x)%2==1,l)))
#print(list(filter(lambda x:len(x)%2==0,l)))

a="abc"
#print(sorted(a))

#anagram
s="listen"
l=["slient","enlist","insel","stone"]
#print()


d={'a':1,'b':2,'c':3,'d':4}
#print abc

s={'dog','cat','rat'}
#join it with @
print("@".join(s))

























