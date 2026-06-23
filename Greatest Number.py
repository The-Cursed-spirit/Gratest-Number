a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
c = int(input("Enter third number : "))

if a >= b:
    if a > c:
        print(" First number is the greatest")

if b >= a:
    if b >c:
        print(" Second number is the greatest")

if c >= b:
    if c > a:
        print(" third number is the greatest")

if a == c :
    if a == b:
        print(" All numbers are same")

if b > a:
    if b == c:
        print("Second and third number are the greatest")

if a > b:
    if a == c:
        print("First and third number are the greatest")