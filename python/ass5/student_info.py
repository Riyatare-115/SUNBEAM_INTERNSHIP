#1. Student Information 
#• Create a dictionary containing a student's name, age, rollnumber, and marks. 
#• Display all the details. 

#• Update the student's marks. 
#• Add a new key called grade.
def fun1():
    student={
    
 "Name" : "Ram",
 "Age" : 30,
 "rollno" : 134,
 "marks":90
}
   # print(f"Name : {student['Name']} ")
    #print(f"age:{student['age']}")
   # print(f"rollno : {student['rollno']} ")
   # print(f"marks : {student['marks']} ")
    print(f"student information :{student}")
    student['marks']=50
    print(f"updated student info:{student}")
    student['grade']='C'
    print(f"student after adding grade:{student}")

fun1()



  