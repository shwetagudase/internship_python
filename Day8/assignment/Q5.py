import mysql.connector

connection= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="manager",
    database="student_course_portal_db",
    use_pure=True
)
course_id = int(input("Enter course id to be deleted : "))
query1 = f"delete from students where course_id = {course_id};"
query2 = f"delete from courses where course_id = {course_id};"

# Student
# course_id = int(input("Enter course id to be deleted : "))



courseCursor = connection.cursor()

courseCursor.execute(query1)

cursor2 = connection.cursor()

cursor2.execute(query2)

connection.commit()
courseCursor.close()
cursor2.close()
connection.close()
