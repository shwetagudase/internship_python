import mysql.connector

connection= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="manager",
    database="student_course_portal_db",
    use_pure=True
)

# course_name = input("Enter course name - ")
# description = input("Enter description - ")
# fees = int(input("Enter fees - "))
# start_date = input("Enter start date (YYYY-MM-DD) - ")
# end_date = input("Enter end date (YYYY-MM-DD) - ")
# video_expire_days = int(input("Enter expiry date  - "))

# query = f"INSERT INTO courses (course_name, description, fees, start_date, end_date, video_expire_days) VALUES ('{course_name}', '{description}', {fees}, '{start_date}', '{end_date}', {video_expire_days});" 

# #CREATE CURSOR 
# courseCursor = connection.cursor()

# courseCursor.execute(query)

# connection.commit()
# courseCursor.close()
# connection.close()


reg_no=int(input("Enter reg_no : "))
name = input("Enter Name - ")
email = input("Enter Email ID - ")
course_id = int(input("Enter Course ID - "))
mobile_no = input("Enter Mobile No - ")

#RETRIVE DATA FROM TABLE
query = f"INSERT INTO students (name, email, course_id, mobile_no) VALUES ('{name}', '{email}', {course_id}, '{mobile_no}');" 

#CREATE CURSOR 
studentCursor = connection.cursor()

#EXECUTE QUERY WITH STUDENTCURSOR
studentCursor.execute(query)

connection.commit()

#CLOSE CURSOR
studentCursor.close()

# close the connection with mysql server
connection.close()

