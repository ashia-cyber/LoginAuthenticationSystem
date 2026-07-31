import tkinter as tk
from tkinter import messagebox
import mysql.connector
window = tk.Tk()
window.title("User Registration")
window.geometry("400x300")
def register():
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if name and email and password:
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="asas@d24",
                database="login_authentication"
            )

            cursor = connection.cursor()

            query = "INSERT INTO users (full_name, email, password) VALUES (%s, %s, %s)"
            values = (name, email, password)

            cursor.execute(query, values)
            connection.commit()

            messagebox.showinfo("Success", "Registration Successful!")

            cursor.close()
            connection.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", str(err))

    else:
        messagebox.showwarning("Warning", "Please fill all fields")
tk.Label(window, text="Full Name").pack(pady=5)
name_entry = tk.Entry(window)
name_entry.pack()

tk.Label(window, text="Email").pack(pady=5)
email_entry = tk.Entry(window)
email_entry.pack()

tk.Label(window, text="Password").pack(pady=5)
password_entry = tk.Entry(window, show="*")
password_entry.pack()

tk.Button(window, text="Register", command=register).pack(pady=10)

window.mainloop()
