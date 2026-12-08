# student performance analysis
import numpy as np
students = np.array(["sneha","minakshi","dev","sahil","harshit"])
print(students)

marks=np.array([
    [15,43,44,75,22],
    [45,35,86,98,12],
    [56,89,57,63,72],
    [78,85,96,88,82],
    [59,65,74,72,81]
])

# student-wisw average
stud_avg=marks.mean(axis=1)
print("Student wise average:",stud_avg)
# sub wise average

sub_avg=marks.mean(axis=0)
print("Sub wise average",sub_avg)

# Num of failed students
failed=(marks<40).sum(axis=1)
print("Num of failed students",failed)

# student needs support
sup=students[stud_avg<50]
print("student needs support:",sup)

# highest marks in each subject
high=marks.max(axis=0)
print("highest marks in each subject:",high)

# lowest marks in each subject
low=marks.min(axis=0)
print("lowest marks in each subject:",low)

# total marks obtained by each student
total=marks.sum(axis=1)
print("total marks obtained by each student",total)

# display which student got how much marks
for i in range(len(students)):
    print(students[i],total[i])

# identify students scoring above 75% average
top_students=students[stud_avg>75]
print("Students above 75:",top_students)    

# add grace marks without allowing any marks to exceed 100
