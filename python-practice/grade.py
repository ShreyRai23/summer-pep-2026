def grade(marks):
    if(marks>100 or marks<0):
        return "Invalid marks"
    
    if marks >= 90:
        return ("A")
    elif marks >= 80:
        return ("B") 
    elif marks >= 70 and marks < 80:
        return ("C")
    elif marks >= 60 and marks < 70:
        return ("D")
    else:
        return ("F")
    
n = int(input("Enter the number of students: "))
list = []

for i in range(n):
    marks = int(input("Enter the marks: "))
    list.append(marks)

print("Grades of all students:")
grade_list = []
for student in list:
    result = grade(student)
    grade_list.append(result)
      
for i in range(n):
    print(grade_list[i], end=",")