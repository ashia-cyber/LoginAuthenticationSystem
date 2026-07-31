import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="asas@d24",
        database="login_authentication"
    )

    if connection.is_connected():
        print("Connected to MySQL successfully!")

except mysql.connector.Error as err:
    print("Error:", err)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()