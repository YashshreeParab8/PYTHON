# student performanvce analysis

import numpy as np
import matplotlib.pyplot as plt

#student names
students=np.array(["charu","bharat","swara","ashish","rohan"])

# marks
marks=np.array([[78,85,94,82],
               [89,70,72,75],
               [88,92,85,74],
               [35,55,42,63],
               [58,63,98,74]
               ])

subjects=["python","dsa","adbms","nt"]
print(marks)
print(students)

# calculate subject wise average
sub_avg=marks.mean(axis=0)

# calculate student wise avaerage
std_avg=marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average:",std_avg)

# line-graph - subject wise average
plt.plot(subjects,sub_avg,color="blue",marker="*",linestyle="-",linewidth=2,markersize=8)
plt.title("Subject wise average")
plt.xlabel("Subjects")  # what we are going to display on x axis
plt.ylabel("Average marks") # on y axis
plt.ylim(0,100)
plt.grid(True)
plt.show()

# bar chart - student wise average
plt.bar(students,std_avg,color=["blue","green","orange","purple"])

plt.title("Student wise average")
plt.xlabel("students")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(axis="y")
plt.show()

# multiple line plots
plt.plot(subjects,marks[0],marker="o",label="charu")
plt.plot(subjects,marks[1],marker="s",label="bharat")
plt.plot(subjects,marks[2],marker="^",label="swara")
plt.plot(subjects,marks[3],marker="d",label="ashish")
plt.plot(subjects,marks[4],marker="",label="rohan")

plt.title("subject wise student performance")
plt.xlabel("subjects")
plt.ylabel("marks")

plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()

# 17/12
# scatter plot-student performance
plt.scatter(
    sub_avg,
    sub_avg[:5],
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student average")

plt.grid(True)
plt.show()

# Scatter plot2
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
stud_marks = np.array([40, 78, 56, 85, 60, 96, 74])
plt.scatter(study_hrs, stud_marks, color="green")
plt.title("Study hours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

#histogram
all_marks = marks.flatten() #converts 2 dimensional array to 1D
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"  
)
plt.title("distribution of student marks ")
plt.xlabel("marks")
plt.ylabel(" frequency")

plt.show()

