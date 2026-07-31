import tkinter as tk
from tkinter import messagebox
import mysql.connector

def update_profile(old_email):
    new_name = name_entry.get()
    new_email = email_entry.get()

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="asas@d24",
            database="login_authentication"
        )

        cursor = connection.cursor()

        query = "UPDATE users SET full_name=%s, email=%s WHERE email=%s"
        values = (new_name, new_email, old_email)

        cursor.execute(query, values)
        connection.commit()

        messagebox.showinfo("Success", "Profile Updated Successfully!")

        cursor.close()
        connection.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Error", str(err))


def open_update_profile(name, email):
    global name_entry, email_entry

    window = tk.Tk()
    window.title("Update Profile")
    window.geometry("400x300")

    tk.Label(window, text="Full Name").pack(pady=5)
    name_entry = tk.Entry(window)
    name_entry.pack()
    name_entry.insert(0, name)

    tk.Label(window, text="Email").pack(pady=5)
    email_entry = tk.Entry(window)
    email_entry.pack()
    email_entry.insert(0, email)

    tk.Button(
        window,
        text="Update Profile",
        command=lambda: update_profile(email)
    ).pack(pady=20)

    window.mainloop()