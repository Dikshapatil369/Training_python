# ==========================================
# PYTHON PRACTICE (LOOPS + FILTER + STRINGS)
# ==========================================

# ---------- 1. Continue Example ----------
print("While loop (skip 5):", end=" ")
i = 1
while i <= 7:
    if i == 5:
        i += 1
        continue
    print(i, end=" ")
    i += 1

print("\nFor loop (skip 5):", end=" ")
for i in range(1, 8):
    if i == 5:
        continue
    print(i, end=" ")


# ---------- 2. Filter words starting with vowel ----------
l = ["apple", "bananasss", "mango", "pinapple", "app"]
print("\n\nWords starting with vowel:",
      list(filter(lambda x: x[0].lower() in "aeiou", l)))


# ---------- 3. Remove falsy values ----------
l = [1, 2, -3, -4, -5, 0, 3, 4, 5, 6, -8]
print("Non-zero values:", list(filter(lambda x: x != 0, l)))


# ---------- 4. Words with at least 2 vowels ----------
l = ["apple", "bananasss", "mango", "pinapple", "app"]

def count_vowels(word):
    return sum(1 for ch in word if ch in "aeiouAEIOU")

print("Words with ≥2 vowels:",
      list(filter(lambda x: count_vowels(x) >= 2, l)))


# ---------- 5. Sum ----------
l = [1, 2, 3, 4, 5, 6]
print("Sum:", sum(l))


# ---------- 6. Strings containing digits ----------
l = ["hello world", "python 3", "abc123", "nodigit"]

print("Strings with digits:",
      list(filter(lambda x: any(ch.isdigit() for ch in x), l)))


# ---------- 7. all() and any() ----------
y = [True, False, True]
print("All:", all(y))
print("Any:", any(y))


# ---------- 8. Armstrong numbers in list ----------
l = [153, 407, 371, 200, 123]

armstrong = list(filter(
    lambda x: x == sum(int(d)**len(str(x)) for d in str(x)), l
))
print("Armstrong in list:", armstrong)


# ---------- 9. Armstrong numbers (1 to 1000) ----------
armstrong_range = list(filter(
    lambda x: x == sum(int(d)**len(str(x)) for d in str(x)),
    range(1, 1001)
))
print("Armstrong (1-1000):", armstrong_range)


# ---------- 10. Prime numbers (1 to 50) ----------
def is_prime(n):
    if n < 2:
        return False
    return all(n % i != 0 for i in range(2, int(n**0.5) + 1))

print("Primes (1-50):", list(filter(is_prime, range(1, 51))))


# ---------- 11. Filter dictionary ----------
emp = [
    {"name": "a", "sal": 10000},
    {"name": "b", "sal": 20000},
    {"name": "c", "sal": 15000}
]

print("Salary ≥15000:",
      list(filter(lambda x: x['sal'] >= 15000, emp)))


# ---------- 12. Filter lists by length ----------
l = [[1,2,3], [1,2], [1], [1,2,3,4], []]

print("Odd length:", list(filter(lambda x: len(x) % 2 == 1, l)))
print("Even length:", list(filter(lambda x: len(x) % 2 == 0, l)))


# ---------- 13. Sorting string ----------
a = "abc"
print("Sorted string:", "".join(sorted(a)))


# ---------- 14. Anagram check ----------
s = "listen"
words = ["silent", "enlist", "insel", "stone"]

print("Anagrams of listen:",
      list(filter(lambda x: sorted(x) == sorted(s), words)))


# ---------- 15. Join set ----------
s = {'dog', 'cat', 'rat'}

print("Joined with @:", "@".join(s))
