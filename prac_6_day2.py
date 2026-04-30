# ==========================================
# PYTHON PRACTICE (LIST COMPREHENSION + STRINGS)
# ==========================================

# ---------- 1. List Comprehension ----------

# Even numbers → square
# Odd numbers → cube
l = [i**2 if i % 2 == 0 else i**3 for i in range(1, 16)]
print("Squares (even) & Cubes (odd):", l)


# ---------- 2. Factorial for Odd Numbers ----------
import math

# Even → same number
# Odd → factorial
l = [i if i % 2 == 0 else math.factorial(i) for i in range(1, 11)]
print("Even same, Odd factorial:", l)


# ---------- 3. Using normal loop (alternative) ----------
print("\nUsing normal loop:")
for i in range(1, 11):
    if i % 2 == 0:
        print(i, end=" ")   # even
    else:
        print(math.factorial(i), end=" ")  # odd factorial


# ---------- 4. String Operations ----------

s = "hello python programming language"

print("\n\nOriginal String:", s)

# Case conversions
print("Upper:", s.upper())
print("Lower:", s.lower())
print("Title:", s.title())
print("Capitalize:", s.capitalize())

# Length and count
print("Length:", len(s))
print("Count of 'g':", s.count("g"))

# Remove spaces
s1 = "   hello  gdss  "
print("\nOriginal with spaces:'", s1, "'")
print("Strip:", s1.strip())      # remove both sides spaces
print("LStrip:", s1.lstrip())   # remove left spaces
print("RStrip:", s1.rstrip())   # remove right spaces

# Indexing
print("\nIndex of 't':", s.index("t"))
print("Index of 't' after position 7:", s.index("t", 7))
print("Last index of 'o':", s.rindex("o"))

# Replace
print("Replace 'l' with '_':", s.replace("l", "_"))


# ---------- 5. Replace & Split ----------

s2 = "hello hello Hello python"

# Case-sensitive replace
print("\nReplace 'hello' with 'hiii':", s2.replace("hello", "hiii"))

# Split string into list
print("Split words:", s2.split())


# ---------- 6. Join Example ----------

words = ['hi', 'hi', 'hi']

# Join list into string
print("\nJoin with space:", " ".join(words))
