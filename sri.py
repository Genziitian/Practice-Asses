import sys

if len(sys.argv) > 1:
    name = sys.argv[1]
else:
    name = "Guest"

print(f"Hello, {name}!")
