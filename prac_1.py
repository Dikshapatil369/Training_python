# ================================
# PYTHON PRACTICE PROGRAM (CLEAN)
# ================================

# ---------- 1. Truthy & Falsy Examples ----------


# Non-empty string → True
if "hello":
    print("Case 1 Output: hii")
else:
    print("Case 1 Output: hello")

# None → False
if None:
    print("Case 2 Output: hii")
else:
    print("Case 2 Output: hello")

# Any non-empty string → True
if "none":
    print("Case 3 Output: hii")
else:
    print("Case 3 Output: hello")


# ---------- 2. Pass / Fail Program ----------

percentage = int(input("\nEnter percentage: "))

if percentage >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")


# ---------- 3. Gender Check ----------

gender = input("\nEnter gender (m/f): ")

if gender == 'm':
    print("Male")
elif gender == 'f':
    print("Female")
else:
    print("Invalid input")


# ---------- 4. Car Service Reminder ----------

current_km = int(input("\nEnter current kilometer: "))
last_service = int(input("Enter last service kilometer: "))

# Calculate difference
diff = current_km - last_service

if diff >= 10000:
    print("Please service your car")
else:
    print("No service required this time")


# ---------- 5. Discount Calculator ----------

p1 = int(input("\nEnter price of product 1: "))
p2 = int(input("Enter price of product 2: "))
p3 = int(input("Enter price of product 3: "))

total = p1 + p2 + p3
print("Total =", total)

# Apply discount based on total amount
if total < 500:
    discount = total * 0.10   # 10% discount
else:
    discount = total * 0.30   # 30% discount

final_price = total - discount

print("Discount =", discount)
print("Final Price =", final_price)


# ---------- 6. Salary Bonus ----------

years = int(input("\nEnter years of experience: "))
salary = int(input("Enter current salary: "))

if years > 5:
    bonus = salary * 0.10
    print("Bonus Approved")
    print("Final Salary =", salary + bonus)
else:
    print("No bonus approved")


# ---------- 7. String Comparison ----------

# Lexicographical comparison (dictionary order)
if "apple" > "banana":
    print("String Compare Output: hii")
else:
    print("String Compare Output: hello")


# ---------- 8. List Operations ----------

l1 = [1, 2, 3, 4]
l2 = [100, 200, 300]

# Add single element
l1.append(56)
print("\nAfter append 56:", l1)

# Add list as a single element
l1.append(l2)
print("After append list:", l1)

# Add elements of list individually
l1.extend(l2)
print("After extend:", l1)


# ---------- 9. Mutable vs Immutable ----------

# List is mutable (same memory location)
l = [1, 2, 3]
print("\nList ID before:", id(l))
l.append("hello")
print("List ID after:", id(l))

# Tuple is immutable (new object created)
t = (1, 2, 3)
print("\nTuple ID before:", id(t))
t = t + (12,)
print("Tuple ID after:", id(t))


# ---------- 10. Identity vs Equality ----------

a = [1, 2, 3]
b = [1, 2, 3]
c = a
d = b.copy()

print("\nEquality (==):")
print(a == b)  # True (same values)
print(a == c)  # True
print(a == d)  # True

print("\nIdentity (is):")
print(a is b)  # False (different objects)
print(a is c)  # True (same object)
print(a is d)  # False


# ---------- 11. List Slicing ----------

lst = [1, 2, 3, 4, 5, "hello", 89.9, True]

print("\nSlicing Examples:")
print(lst[0:-1:2])  # step slicing
print(lst[0:5])     # first 5 elements
print(lst[3:6])     # index 3 to 5
print(lst[4])       # single element
print(lst[6])       # single element

print("Length:", len(lst))


# ---------- 12. Chained Comparison ----------

if 2 < 5 > 10:
    print("\nChained Comparison: hii")
else:
    print("\nChained Comparison: byeee")
