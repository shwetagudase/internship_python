import mysql.connector


def getBDConnection():
    connection = mysql.connector.connect(
    host="localhost",
    port = 3306,
    user = "root",
    password = "manager",
    database = "student_course_portal_db",
    use_pure = True
)
    return connection