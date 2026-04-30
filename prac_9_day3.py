# ==========================================
# HIGHER ORDER FUNCTIONS + COMPREHENSIONS
# ==========================================

# ---------- 1. Higher Order Function ----------
def sqr(x):
    return x ** 2

def apply_func(func, val):
    return func(val)

print("Square using HOF:", apply_func(sqr, 5))


# ---------- 2. map() ----------
l = [1, 2, 3, 4, 5, 6]

# Square using normal function
def square(x):
    return x * x

print("Squares (map):", list(map(square, l)))

# Square using lambda
print("Squares (lambda):", list(map(lambda x: x*x, l)))


# ---------- 3. filter() ----------
l = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Even numbers
print("Even numbers:", list(filter(lambda x: x % 2 == 0, l)))

# Remove falsy values
l = [0, 3, 0.0, 6, [], None, "raj", ""]
print("Filtered truthy:", list(filter(None, l)))


# ---------- 4. map + filter ----------
l = [" 5", "raj", "94", "6", "ram"]

# Keep only digits and convert to int
result = list(map(int, filter(lambda x: x.strip().isdigit(), l)))
print("Digits only:", result)


# ---------- 5. Multiple lists with map ----------
l1 = [1, 2]
l2 = [10, 20, 30]

# Multiply elements (shortest list considered)
print("Multiply lists:", list(map(lambda x, y: x*y, l1, l2)))


# ---------- 6. String operations ----------
l = [" hi", "hello  ", " welcome"]
print("Trimmed:", list(map(lambda x: x.strip(), l)))


# ---------- 7. Palindrome filter ----------
l = ["madam", "hello", "level", "aba"]
print("Palindromes:", list(filter(lambda x: x == x[::-1], l)))


# ---------- 8. List Comprehension ----------
# Even → square, Odd → negative
l = [1,2,3,4,5,6,7,8,9,10]
print("Even square, odd negative:", [x**2 if x%2==0 else -x for x in l])


# ---------- 9. Set Comprehension ----------
# Numbers divisible by 2 and 3
s = set(range(1, 31))
print("Divisible by 2 & 3:", {x for x in s if x%2==0 and x%3==0})


# ---------- 10. Remove duplicates ----------
l = [1,2,3,2,1,2,3,4,5]
print("Unique values:", set(l))


# ---------- 11. Cartesian Product ----------
l1 = [1, 2]
l2 = ['a', 'b', 'c']
print("Cartesian product:", {(i, j) for i in l1 for j in l2})


# ---------- 12. Dictionary Comprehension ----------
# Squares
print("Squares dict:", {i: i**2 for i in range(1, 11)})

# Even / Odd
print("Even-Odd dict:", {i: "even" if i%2==0 else "odd" for i in range(1, 11)})

# Word length
l = ["maggi", "pizza"]
print("Word length:", {i: len(i) for i in l})

# Frequency count
s = "burger"
print("Frequency:", {i: s.count(i) for i in s})


# ---------- 13. Prime check ----------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("Prime map:", {x: is_prime(x) for x in range(1, 21)})


# ---------- 14. Zip to dictionary ----------
l1 = [1,2,3,4]
l2 = ["a","b","c","d"]
print("Zipped dict:", dict(zip(l1, l2)))


# ---------- 15. Reverse dictionary ----------
d = {"a":1, "b":2}
print("Reversed dict:", {v:k for k,v in d.items()})


# ---------- 16. match-case (Python 3.10+) ----------
ch = 3

match ch:
    case 1:
        print("Hi")
    case 2:
        print("Hello")
    case 3:
        print("Welcome")
    case _:
        print("Invalid")
