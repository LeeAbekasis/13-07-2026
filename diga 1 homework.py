#start
number = int(input("number of students"))
min_grade = 100
while number > 0:
    grade = int(input("grade"))
    number = number - 1
    if grade <= min_grade:
        min_grade = grade
print(min_grade)
#stop