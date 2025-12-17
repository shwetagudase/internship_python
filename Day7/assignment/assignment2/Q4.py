def function1():
    student = {"roll_num":2202, "Name":"Ram", "STD":10, "Marks":98}
    stud={"name":"shweta"}
    print(student)

    # print(f"Name = {student["Name"]}")

    # print(f"student roll number = {student["roll_num"]}, name = {student["Name"]}, Std = {student["STD"]}, marks out of 100 = {student['Marks']}")
    student.update(stud)
    print(student)
    student["email"]="shweta@gmail.com"
    print(student)
function1()