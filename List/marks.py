# marks = [60,80,30,40]
# if max(marks):
#     print("maximum marks are:", max(marks))

list = [2,4,5,4,9,87,69]
for num in list:
    if num % 2 == 0:
        print("even number found in the list")
        break
else:
    print("no even number found in the list")