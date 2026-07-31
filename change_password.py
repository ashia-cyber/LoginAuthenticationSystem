import tkinter as tk
from tkinter import messagebox
import mysql.connector

def change_password(email):
    new_password = password_entry.get()

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="asas@d24",
            database="login_authentication"
        )

        cursor = connection.cursor()

        query = "UPDATE users SET password=%s WHERE email=%s"
        values = (new_password, email)

        cursor.execute(query, values)
        connection.commit()

        messagebox.showinfo("Success", "Password changed successfully!")

        cursor.close()
        connection.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Error", str(err))


def open_change_password(email):
    global password_entry

    window = tk.Tk()
    window.title("Change Password")
    window.geometry("400x200")

    tk.Label(window, text="New Password").pack(pady=10)

    password_entry = tk.Entry(window, show="*")
    password_entry.pack()

    tk.Button(
        window,
        text="Update Password",
        command=lambda: change_password(email)
    ).pack(pady=20)

    window.mainloop()