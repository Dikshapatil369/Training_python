#higher order function : modify

"""
x=lambda no1
print(filter(lambda()))
"""
"""
def sqr(x):
    return x**2
def other(sqr,val):
    return sqr(val)
#print(other(sqr,5))

#map()

l=[1,2,3,4,5,6]
def fun(x):
    return x*x
sqr=list(map(fun,l))
#print(sqr)

data =list(map(lambda x:x*x,l))
#print(data)

#filter function :find
l=[1,2,3,4,5,6,7,8,9]
def fun(x):
    if x%2==0:
        return x
data = list(filter(fun,l))
#print(data)

l=[1,2,3]
data = list(map(lambda x: x+1,l))
#print(data)

#print(list(map(lambda x: x+1,l)))
l=["10","20","30"]
data = list(map(lambda x:int(x),l))
#print(data)

l1=["a","b","c"]
l2=["x","y","z","p","q"]
data =list(map(lambda :x , ))
#print(data)

#print(list(map(lambda x,y:x*y,[1,2],[10,20,30])))
t=(1,2,3,4)
#print(list(map(lambda x: x**2,t)))

#data={"roll":3,"name":"ram"}
data ={"a":"1","b":"2","c":"3"}
#print(dict(map(lambda k:k[0],int(k[1]),data.items())))


l=[1,2,3,4,5,6,7]
#print(list(map(lambda x:x if x%2==0 else -x,l)))

l["hello student welcome","a b"]
#op=[3,2]
#print(list(map(lambda x : x.split(" "))))
"""
"""
x=83.2344
#op=83.23
#print(f"{x:.2f}")

l=[78.6534,67.3,6.123,90.8765]
#print(list(map(lambda x: f"{x:.2f}",l)))

l=[1,2,3,4,5,6,7,8,9,10]
#print(list(map(lambda x: x**2 if x%2==0 else x,l)))
l=[1,2,3,4,5,6,7,8,9,10]
#print(list(map(filter(lambda x: x**2 if x%2==0 else 0,l))))

l=list(range(1,11))
#list(map(lambda y:y**2,(filter(lambda x:x))))

l=[" hi","hello  "," welcome"]
#print(list(map(lambda x:x.strip(),l)))

l=[" 5","raj","94","6","ram"]
#op=[5,94,6]
#print(list(map(lambda y: int(y),(filter(lambda x:x.strip().isdigit(),l)))))
l=[0,3,0.0,6,[],None,"raj",""]
#print(list((filter(lambda x:x not in [0,0.0,[],None,""],l))))
data=list(filter(lambda x:x,l))
data=list(filter(None,l))
#print(data)

l=["madam","hello","level","aba"]
#print(list(filter(lambda x:x==x[::-1],l)))
l=[1,2,3,4,5,6,7,8,9,10]
def fun(x):
    if x>1:
        for i in range(1,11):
            x
#print(list(filter(lambda x:x if x%1==0 and x%x==0 else 0,l)))

l=[range(1,11)]
#list input 1 to 10 sqr it and display set
#even odd
#take list and remove the duplicate
#string vowel display in list

s="python programm"
v="aeiouAEIOU"
s1=[]
for i in s:
    if i not in v:
       s1+=i
#print(s1)
l=[range(1,11)]
#print(set(map(lambda x: x if x%2==0 else 0,l)))

#print(s:={i for i in range(1,11)})
#print(i for i in range(1,11))
l=[1,2,3,4,5,6,7,8,9,10]
#print(set(filter(lambda x: x**2 if x%2==0 else 0,l)))
#print(set(map))
#op={(1,'odd'),(2,'even')}
#opl1=[1,2,3]
#op=[10,20]
#op=[11,12,13,21,22,23]

#prim 1,20
#complete divisible by 2 and 3(1,30)

#l=[range(1,31)]

#l1=[1,2]
#l2['a','b','c']  {(1,"a"),(1,"b")}


s=set(range(1,30))
#print(set(map(lambda x: x if x%2==0 and x%3==0 else 0,s)))

s=[1,2,3,2,1,2,3,4,5,7,6,5,4,3,5,4,2,9,6,5]
#print(set(map(lambda x:x,s)))

#cartison product
l1=[1,2]
l2=['a','b','c']
#print({(i,j) for i in l1 for j in l2})


#-----dict---------

#print(d:={i:i**2 for i in range(1,11)})

#print(d:={i:"even" if i%2==0 else "odd" for i in range(1,11)})

l=["maggi","pizza"]
#print({i:len(i) for i in l})

s="burgur"
#print({i:s.count(i)for i in s})

def isprime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
           return False
    return True
#print({x:isprime(x) for x in range(1,21)})


d={"a":1,"b":2}
#print({j:i for i,j in d.items()})


l1=[1,2,3,4]
l2=["a","b","c","d"]
#print(dict(zip(l1,l2)))
#print({for i,j in zip(l1,l2)})

d={"a":1,"b":32,"c":34,"d":33}
print({i if i>10 else 0 for i in d.values()})

print({i:i. for i in range(1,7)})
"""

#------------match case -----------
"""
#ch=3
match ch:
    case 1:
        print("hii")
    case 2:
        print("hello")
    case 3:
        print("welcome")
    case _:
        print("invalid")
"""













