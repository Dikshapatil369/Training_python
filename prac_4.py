# ==========================================
# WHILE LOOP PRACTICE (Q39 to Q42 - CLEAN)
# ==========================================

# ---------- Question 39 ----------
# Print numbers from start and end alternately
# Example (n=5): 1 5 2 4 3

n = int(input("Enter number: "))

start = 1
end = n

print("Output:", end=" ")

# Continue until start crosses end
while start <= end:
    print(start, end=" ")

    # Avoid duplicate printing when start == end (middle element)
    if start != end:
        print(end, end=" ")

    start += 1
    end -= 1


# ---------- Question 40 ----------
# Series: 1^2 -2^2 +3^2 -4^2 ... up to n terms

i = 1
n = 10

print("\n\nSeries:", end=" ")

while i <= n:
    square = i * i

    if i % 2 == 0:
        print(-square, end=" ")   # even → negative
    else:
        print(square, end=" ")    # odd → positive

    i += 1


# ---------- Question 41 ----------
# Keep taking input until user enters 100
# Find sum of all entered numbers (excluding 100)

total = 0

num = int(input("\n\nEnter number (100 to stop): "))

while num != 100:
    total += num
    num = int(input("Enter number: "))

print("Total of numbers =", total)


# ---------- Question 42 ----------
# Find factors of a number

num = int(input("\nEnter number: "))

i = 1
print("Factors of", num, "are:", end=" ")

while i <= num:
    if num % i == 0:
        print(i, end=" ")
    i += 1
