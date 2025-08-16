gradeCounter = 0
sum = 0
grade = int(input("Enter your grade: "))

while grade != 0:
    gradeCounter += 1
    sum += grade
    average = sum / gradeCounter
    grade = int(input("Enter your grade: "))

    print("Your average is:", average)



