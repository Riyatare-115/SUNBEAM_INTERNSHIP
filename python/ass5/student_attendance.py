#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
#• Display the topper. 


def fun1():
    student={
    
 "ram" : 20,
 "sita" : 30,
 "laksman" : 50,
 "sima":90
}
    name=input("enter name:")
    print(f"student:{student}:")
    student['riya']=100
    print(f"updated list:{student}")


    

    if name in student:
        print("student is founded")
    else:
        print("student is not found")
    student['ram']=70
    print(f"updated list={student}")

    del student['sita']
    print(f"After removing={student}")
        
fun1()