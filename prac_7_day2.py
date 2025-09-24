"""
#function with no arg no return
def msg():
    print("hello python")
msg()
#function with arg return
def add(a,b):
    return a+b
a=int(input("enter no"))
b=int(input("enter no"))
print(add(a,b))
#function with arg no return
def add(a,b):
    c=a+b
    print(c)
add(10,20)
#function no arg with return
def add():
    a=10
    b=20
    return a+b
    print(a+b)

print(add())
"""
"""
def add(a,b):
    return a+b

print(add(int(input("enter no")), int(input("enter no"))))
#function replacement
def add(a,b):
    return a+b
def add(a,b,c):
    return a+b+c
print(add(1,2))

"""

def add (a,b,c=None):
    if c==None:
        print(a+b)
    else:
        print(a+b+c)

def add (a,b,c=None):
    if c==None:
        print(a,b)
    else:
        print(a,b,c)
#add(b=10,a=20)

#keyword only arg function
        
def add(*,a,b):
    print(a+b)
#add(a=1,b=2)

def add(a,*,b):
    print(a+b)
#add(1,b=2)

def fun(*a):
    print(a)
#fun(1)
#fun(1,2,3)
#seeee laterrrrrrr
def fun(*a):
    s=s
    for i in a:
        s=s+i
    print(s)
#fun(1,2,3)

def fun(x,y,*a):
    print(x)
    print(y)
    print(a)
#fun(1,2,3,4,5)
"""
x=(1,2,3)
p,q,r=x
print(x)
print(p)
print(q)
Print(r)
"""
"""
x=(1,2,3,4,5)
p,q,*r=x
print(x)
print(p)
print(q)
print(r)
"""
# variable kw argument (key , pair)
def fun(**a):
    print(a)
#fun(a=1 ,b=2,c=3)

#positional only argument
def fun (a,/,b):
    print(a)
    print(b)
#fun(1,2)
#fun(a=1,a=2)
#fun(1,b=8)

def fun(a,/,b,*,c):
    print(a,b,c)
#fun(1,2,c=3)
#fun(1,b=2,c=3)
#fun(a=1,b=2,c=3)

"""
def fun():
    x=20
    print(x)

def fun2():
    print(x)
x=30
fun()
fun2()



def fun():
    x=20
    print(x)

def fun2(x):
    print(x)
fun()
fun2()
"""

def out():
    print("outside function")
    def inside():
        print("inside function")
    #inside()

#out()

def home():
    def fun1():
        print("t1")
        print("t2")
        print("t3")
    print("wife ..........")
    #fun1()
    print("ahgfiferkjui")
#home()

def home():
    print("t1")
    print("t2")
    print("t1")
    print("t3")
    print("t1")
    print("t4")
#home()

def home():
    def t1():
        print("t1")
    t1()
    print("t2")
    t1()
    print("t3")
    t1()
    print("t4")
#home()

#def fun(a,b)#para
#fun(10,20)#arg


#type hint function annotations

def add(a:int,b:int)->int:
    return a+b
#print(add("hii","hello"))
#print(add.__annotations__)

# custome types
x=int

def get_unm(uid:x)->str:
    return f"uid = {uid}"
#print(get_unm(10))




















    


































