# a = int(input("Enter first num: "))
# b = int(input("Enter second num: "))
# c = int(input("Enter third num: "))

# if a > b and a > c:
#     print(a, "is greatest")
# elif b > a and b > c:
#     print(b, "is greatest")
# else:
#     print(c, "is greatest")

marks = int(input("Enter marks: "))

if marks > 90:
    print("O")
elif marks > 80:
    print("E")
elif marks > 70:
    print("A")
elif marks > 60:
    print("B")
elif marks > 50:
    print("C")
elif marks > 23:
    print("D")
else:
    print("Fail")

