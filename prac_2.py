# ==========================================
# PYTHON PRACTICE PROGRAM (CLEAN + CORRECT)
# ==========================================

# ---------- 1. Student Marks + Attendance + Sports ----------

m1 = int(input("Enter marks 1: "))
m2 = int(input("Enter marks 2: "))
m3 = int(input("Enter marks 3: "))

attendance = float(input("Enter your attendance (%): "))
sport = input("Do you play sports? (y/n): ")

# Calculate total and percentage
total = m1 + m2 + m3
percent = total / 3

# Add bonus if student plays sports
if sport == 'y':
    print("2% extra added for sports")
    percent += 2

print("Percentage =", percent)

# Check attendance condition
if attendance >= 75:
    print("Eligible based on attendance")
else:
    print("Low attendance")


# ---------- 2. Salary Calculation ----------

sal = int(input("\nEnter salary: "))

# Apply different HRA and DA based on salary
if sal > 10000:
    hra = sal * 0.4
    da = sal * 0.09
else:
    hra = sal * 0.3
    da = sal * 0.11

gross_salary = sal + hra + da

print("HRA =", hra)
print("DA =", da)
print("Gross Salary =", gross_salary)


# ---------- 3. Positive / Negative / Zero ----------

num = int(input("\nEnter a number: "))

if num > 0:
    result = 1
elif num < 0:
    result = -1
else:
    result = 0

print("Result =", result)


# ---------- 4. Grade System (FIXED LOGIC) ----------

m1 = int(input("\nEnter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))

total = m1 + m2 + m3
percent = total / 3

print("Percentage =", percent)

# Correct grading conditions
if percent < 40:
    print("Fail")
elif percent < 50:
    print("Pass")
elif percent < 60:
    print("Grade C")
elif percent < 70:
    print("Grade B")
elif percent < 80:
    print("Grade A")
else:
    print("Distinction")


# ---------- 5. Short If (Ternary Operator) ----------

x = 32

# Simple if-else in one line
print("\nSmall check:", "hii" if x < 20 else "byee")

# Even or odd
print("Even" if x % 2 == 0 else "Odd")


# ---------- 6. Number Range Check ----------

no = 15

# Normal if-elif
if no > 20:
    print("\nGreater")
elif no < 10:
    print("Smaller")
else:
    print("Between")

# Same logic using ternary operator
print("Greater" if no > 20 else "Between" if no > 10 else "Smaller")


# ---------- 7. Percentage Classification (FIXED) ----------

per = int(input("\nEnter percentage: "))

# Correct condition (your earlier logic was wrong)
if per > 75 and per <= 100:
    print("Distinction")
elif per > 40:
    print("Pass")
else:
    print("Fail")
