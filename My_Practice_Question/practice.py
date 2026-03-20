"""Python operators — short examples.

Run this file and compare the printed results.
"""

# number = input("Enter a number=")
# number = int(number)
# print(type(number), 'number is:', number)


print("\n1) / vs // vs %  (division family)")
a = 7
b = 2

c1 = a / b  # true division -> always float
print("a / b ->", c1, type(c1))

c2 = a // b  # floor division -> quotient only (rounds down)
print("a // b ->", c2, type(c2))

r = a % b  # modulo -> remainder
print("a % b ->", r, type(r))


print("\n2) **  (power)")
print("2 ** 3 ->", 2 ** 3)  # exponent (2 raised to 3)


print("\n3) :=  (walrus — Python 3.8+)")
text = "   hello   "
if (clean := text.strip()):  # assign + use in the same expression
	print("clean ->", clean)
	print("len(clean) ->", len(clean))


print("\n4) |  (dict merge — Python 3.9+)")
defaults = {"host": "localhost", "port": 8000}
override = {"port": 9000}
merged = defaults | override  # merge dicts (right side wins on same keys)
print("merged ->", merged)


print("\n5) in / not in  (membership)")
print("'py' in 'python' ->", "py" in "python")  # True if found
print("3 not in [1,2,3] ->", 3 not in [1, 2, 3])  # True if not found

a="pritesh"
print("p" in a)

my_liat=[1,2,3,4,5]
print(3 in my_liat)