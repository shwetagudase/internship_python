import mysql.connector

connection= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="manager",
    database="student_course_portal_db",
    use_pure=True
)

course_name = (input("Enter course name whose fees to be changed : "))
fees = int((input("Enter new fee: ")))

query1 = f"update courses set fees = '{fees}' where course_name = '{course_name}';"

courseCursor = connection.cursor()

courseCursor.execute(query1)

connection.commit()
courseCursor.close()
connection.close()


reg_no = int((input("Enter register no whose mobile no to be changed : ")))
mobile_no = (input("Enter new mobile no : "))

query2 = f"update students set mobile_no = '{mobile_no}' where reg_no = {reg_no};"
courseCursor = connection.cursor()

courseCursor.execute(query2)

connection.commit()
courseCursor.close()
connection.close()