import mysql.connector

connection= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="manager",
    database="student_course_portal_db",
    use_pure=True
)

query = "select * from students";
query1="select * from courses";

studcursor = connection.cursor()
coursecursor=connection.cursor()

# execute qeury with cursor
studcursor.execute(query)
students = studcursor.fetchall()


# get required data from cursor
coursecursor.execute(query1)
courses=coursecursor.fetchall()

# print students data
#print(students)

for student in students:
    print(student)

for course in courses:
    print(course)
    
# close the cursor
studcursor.close()
coursecursor.close()

# close connection with mysql server
connection.close()