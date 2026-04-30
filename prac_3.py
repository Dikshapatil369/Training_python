# ==========================================
# PYTHON WHILE LOOP PRACTICE (CLEAN VERSION)
# ==========================================

# ---------- 1. Print "ram" 5 times ----------
n = 1
while n <= 5:
    print("ram")
    n += 1


# ---------- 2. Print numbers ----------
print("\n1 to 10:")
n = 1
while n <= 10:
    print(n)
    n += 1

print("\n1 to 50:")
n = 1
while n <= 50:
    print(n)
    n += 1


# ---------- 3. Reverse numbers ----------
print("\n10 to 1:")
n = 10
while n >= 1:
    print(n)
    n -= 1

print("\n100 to 1:")
n = 100
while n >= 1:
    print(n)
    n -= 1


# ---------- 4. Print numbers based on input ----------
num = int(input("\nEnter a number: "))
i = 1

if num > 0:
    while i <= num:
        print(i)
        i += 1
else:
    while i >= num:
        print(i)
        i -= 1


# ---------- 5. Print even numbers from 1 to 20 ----------
print("\nEven numbers (1 to 20):")
no = 1
while no <= 20:
    if no % 2 == 0:
        print(no)
    no += 1   # IMPORTANT: increment outside if


# ---------- 6. Print A to Z ----------
print("\nAlphabets A to Z:")
i = 65   # ASCII of 'A'
while i <= 90:
    print(chr(i), end=" ")
    i += 1


# ---------- 7. Print a-z or A-Z based on input ----------
choice = input("\n\nEnter 'a' for lowercase or 'A' for uppercase: ")

if choice == "a":
    c = ord('a')
    while c <= ord('z'):
        print(chr(c), end=" ")
        c += 1
else:
    c = ord('A')
    while c <= ord('Z'):
        print(chr(c), end=" ")
        c += 1


# ---------- 8. Sum of first 5 numbers ----------
print("\n\nSum of first 5 numbers:")
i = 1
total = 0

while i <= 5:
    total += i
    i += 1

print("Sum =", total)


# ---------- 9. Sum up to n ----------
n = int(input("\nEnter number for sum: "))
i = 1
total = 0

while i <= n:
    total += i
    i += 1

print("Sum =", total)


# ---------- 10. Print numbers between two values ----------
a = int(input("\nEnter start value: "))
b = int(input("Enter end value: "))

print("Numbers between:")
temp = a
while temp <= b:
    print(temp)
    temp += 1


# ---------- 11. Sum between two numbers ----------
temp = a
sum1 = 0

while temp <= b:
    sum1 += temp
    temp += 1

print("Sum =", sum1)


# ---------- 12. Multiplication table ----------
print("\nTable of 2:")
i = 1
while i <= 10:
    print("2 *", i, "=", 2 * i)
    i += 1


# ---------- 13. Reverse multiplication table ----------
print("\nReverse table of 2:")
i = 10
while i >= 1:
    print("2 *", i, "=", 2 * i)
    i -= 1


# ---------- 14. Factorial ----------
num = int(input("\nEnter number for factorial: "))
fact = 1
i = 1

while i <= num:
    fact *= i
    i += 1

print("Factorial =", fact)
