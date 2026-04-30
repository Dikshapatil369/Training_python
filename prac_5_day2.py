# ==========================================
# PYTHON MIXED PRACTICE (CLEAN VERSION)
# ==========================================

# ---------- 1. Ternary Operator ----------
no = 10

# This line alone does nothing (no print)
"hiii" if no > 20 else "hello"

# Correct usage with print
print("Ternary Output:", "hiii" if no > 20 else "hello")


# ---------- 2. Print Digits in Reverse Order ----------
num = int(input("\nEnter number: "))

temp = num
print("Digits in reverse:", end=" ")
while temp > 0:
    digit = temp % 10
    print(digit, end="")
    temp = temp // 10


# ---------- 3. Reverse Number (Logic Method) ----------
num = int(input("\n\nEnter number to reverse: "))

rev = 0
temp = num

while temp > 0:
    last_digit = temp % 10
    rev = rev * 10 + last_digit
    temp = temp // 10

print("Reversed number =", rev)


# ---------- 4. Reverse Number (String Method) ----------
num = int(input("\nEnter number again: "))
rev = int(str(num)[::-1])
print("Reversed (string method) =", rev)


# ---------- 5. Prime Number Check ----------
num = int(input("\nEnter number to check prime: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
else:
    print("Not Prime")


# ---------- 6. List Traversal ----------
l = [1, 2, 3, 4, 5]

print("\nList elements (for-each):", end=" ")
for i in l:
    print(i, end=" ")

print("\nList elements (index):", end=" ")
for i in range(len(l)):
    print(l[i], end=" ")


# ---------- 7. Find Min, Max, Sum ----------
l = [12, 45, 32, 78, 13, 4]

print("\n\nMin =", min(l))
print("Max =", max(l))

total = 0
for i in l:
    total += i
print("Sum =", total)


# ---------- 8. Remove Duplicates ----------
l = [1, 2, 3, 2, 4, 5, 3]

unique = []
for i in l:
    if i not in unique:
        unique.append(i)
    else:
        print("Duplicate found:", i)

print("Unique list:", unique)


# ---------- 9. Sorting (Bubble Sort) ----------
l = [2, 5, 4, 8, 76, 3, 21, 23]

for i in range(len(l)):
    for j in range(0, len(l) - 1):
        if l[j] > l[j + 1]:
            l[j], l[j + 1] = l[j + 1], l[j]

print("\nSorted list:", l)
print("Second largest:", l[-2])


# ---------- 10. List Comprehension ----------

# Squares of even numbers, cubes of odd numbers
l = [i**2 if i % 2 == 0 else i**3 for i in range(1, 16)]
print("\nSquares (even) & cubes (odd):", l)


# ---------- 11. Factorial using list comprehension ----------
import math

l = [i if i % 2 == 0 else math.factorial(i) for i in range(1, 11)]
print("Even numbers same, odd factorial:", l)
