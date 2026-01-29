marks=[60,56,43,65,4.2]
print (marks)

list.sort(marks)
print("sorted list is:",marks)
marks.reverse()
print("reversed list is:",marks)

marks.count(65)
print("count of 65 is:",marks.count(65))
marks.pop(2)
print("after popping index 2:",marks)

marks[2:3:1]
print("slicing from index 2 to 3 is:",marks[2:3:1])