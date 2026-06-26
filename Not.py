a = 10
b = 15
c = 15

print(not(a == b))

print(not(b == c))

a = "Python"
b = "Coding"

if not(a == b):
    print(a, 'and', b, 'are different')

a = 4
b = 5
if not ((a == 1) == (b == 5)):
    print("hello")

num = int(input("Enter a number:"))
if not(num%2 == 0):
    print("The number is odd")
