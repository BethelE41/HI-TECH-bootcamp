# Average height of students
student_height=input("Input list of students height").split()
for n in range(0, len(student_height)):
    student_height[n]=int(student_height[n])
print(student_height)

# total=sum(student_height)
# average=total/len(student_height)
totalHeight=0
no_student=0
for height in student_height:
    totalHeight+=height
    no_student+=1
average=totalHeight/no_student
print(f"Average students height is: {average}")