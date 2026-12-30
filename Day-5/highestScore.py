# the highest scorrer in the class
student_scores=input("List of students score").split()
for n in range(0,len(student_scores)):
    student_scores[n]=int(student_scores[n])
max_value=0
for student in student_scores:
    if student > max_value:
        max_value=student
         

print(f"The highest score is : {max_value}")
# print(max(student_scores))