# ==========================================
# PYTHON FUNCTIONS PRACTICE (CLEAN VERSION)
# ==========================================

# ---------- 1. Function: No argument, No return ----------
def msg():
    print("Hello Python")

msg()


# ---------- 2. Function: With argument, With return ----------
def add(a, b):
    return a + b

x = int(input("\nEnter number 1: "))
y = int(input("Enter number 2: "))
print("Sum =", add(x, y))


# ---------- 3. Function: With argument, No return ----------
def add_print(a, b):
    c = a + b
    print("Sum =", c)

add_print(10, 20)


# ---------- 4. Function: No argument, With return ----------
def fixed_add():
    a = 10
    b = 20
    return a + b

print("Fixed sum =", fixed_add())


# ---------- 5. Default Argument ----------
def add_optional(a, b, c=None):
    if c is None:
        print("Sum =", a + b)
    else:
        print("Sum =", a + b + c)

add_optional(2, 3)
add_optional(2, 3, 4)


# ---------- 6. Keyword-only Arguments ----------
def add_kw_only(*, a, b):
    print("Keyword-only sum =", a + b)

add_kw_only(a=5, b=10)


# ---------- 7. Mixed Arguments ----------
def add_mixed(a, *, b):
    print("Mixed sum =", a + b)

add_mixed(5, b=10)


# ---------- 8. Variable Length Arguments (*args) ----------
def show_args(*a):
    print("Arguments tuple:", a)

show_args(1)
show_args(1, 2, 3)


# ---------- 9. Sum using *args ----------
def sum_all(*a):
    total = 0
    for i in a:
        total += i
    print("Sum of all =", total)

sum_all(1, 2, 3, 4)


# ---------- 10. Mixed *args ----------
def demo(x, y, *a):
    print("x =", x)
    print("y =", y)
    print("extra args =", a)

demo(1, 2, 3, 4, 5)


# ---------- 11. Tuple Unpacking ----------
x = (1, 2, 3)
p, q, r = x
print("\nTuple:", x)
print("p =", p, "q =", q, "r =", r)

x = (1, 2, 3, 4, 5)
p, q, *r = x
print("p =", p, "q =", q, "rest =", r)


# ---------- 12. Variable Keyword Arguments (**kwargs) ----------
def show_kwargs(**a):
    print("Keyword arguments:", a)

show_kwargs(a=1, b=2, c=3)


# ---------- 13. Positional-only Arguments ----------
def pos_only(a, /, b):
    print("a =", a, "b =", b)

pos_only(1, 2)
# pos_only(a=1, b=2) ❌ not allowed


# ---------- 14. Combined Arguments ----------
def full_args(a, /, b, *, c):
    print("a =", a, "b =", b, "c =", c)

full_args(1, 2, c=3)


# ---------- 15. Scope Example ----------
x = 30

def fun1():
    x = 20
    print("Inside fun1:", x)

def fun2():
    print("Inside fun2:", x)

fun1()
fun2()


# ---------- 16. Nested Function ----------
def outer():
    print("\nOutside function")

    def inner():
        print("Inside function")

    inner()

outer()


# ---------- 17. Reusable Nested Calls ----------
def home():
    def t1():
        print("t1")

    t1()
    print("t2")
    t1()
    print("t3")
    t1()
    print("t4")

home()


# ---------- 18. Type Hint (Annotations) ----------
def add_typed(a: int, b: int) -> int:
    return a + b

print("\nTyped sum =", add_typed(10, 20))
print("Annotations:", add_typed.__annotations__)


# ---------- 19. Custom Type Hint ----------
UserID = int

def get_user(uid: UserID) -> str:
    return f"User ID = {uid}"

print(get_user(101))
