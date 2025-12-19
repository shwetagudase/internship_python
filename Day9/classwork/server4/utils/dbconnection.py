import mysql.connector

def getdbconnection():
    connection=mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="manager",
        database="aiml_db",
        use_pure=True
    )

    return connection
