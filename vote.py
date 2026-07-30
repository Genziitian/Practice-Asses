import sys

name = sys.argv[1]
age = int(sys.argv[2])

print("Name:", name)
print("Age:", age)

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible")
