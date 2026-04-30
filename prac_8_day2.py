# ==========================================
# PYTHON PRACTICE (LAMBDA + SERIES + LISTS)
# ==========================================

# ---------- 1. Lambda Function ----------
# Square of a number
sqr = lambda x: x * x
print("Square of 5:", sqr(5))

# Direct lambda call
print("Square using direct lambda:", (lambda x: x**2)(5))


# ---------- 2. Filter with Lambda ----------
l = list(range(1, 11))

# Even numbers
even = list(filter(lambda x: x % 2 == 0, l))
print("Even numbers:", even)

# Odd numbers
odd = list(filter(lambda x: x % 2 != 0, l))
print("Odd numbers:", odd)


# ---------- 3. Convert string list to int ----------
l = ["5", "4", "3"]

# Using lambda
l1 = list(map(lambda x: int(x), l))
print("Converted to int:", l1)


# ---------- 4. Max using Lambda ----------
max_val = lambda a, b: a if a > b else b
print("Max of 23 and 45:", max_val(23, 45))


# ---------- 5. List Comprehension ----------
# Squares from 1 to 10
sq_list = [i**2 for i in range(1, 11)]
print("Squares:", sq_list)

# Increment each number
inc_list = [i + 1 for i in range(1, 11)]
print("Incremented:", inc_list)


# ---------- 6. Fibonacci Series ----------
n = int(input("\nEnter number for Fibonacci: "))

a, b = 0, 1
print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b


# ---------- 7. Armstrong Number ----------
num = int(input("\n\nEnter number: "))

sum1 = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum1 += digit ** 3   # for 3-digit numbers
    temp //= 10

if num == sum1:
    print(num, "is Armstrong")
else:
    print(num, "is not Armstrong")


# ---------- 8. Merge Two Lists ----------
l1 = [2, 1, 3]
l2 = [4, 6, 8]

merged_list = []

for i in l1:
    merged_list.append(i)

for j in l2:
    merged_list.append(j)

print("Merged List:", merged_list)

# Shortcut (better way)
print("Merged (shortcut):", l1 + l2)


# ---------- 9. Armstrong Numbers in Range ----------
lower = int(input("\nEnter lower range: "))
upper = int(input("Enter upper range: "))

print("Armstrong numbers between", lower, "and", upper, ":")

for num in range(lower, upper + 1):
    temp = num
    sum1 = 0
    digits = len(str(num))   # works for any number

    while temp > 0:
        digit = temp % 10
        sum1 += digit ** digits
        temp //= 10

    if num == sum1:
        print(num)
