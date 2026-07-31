import tkinter as tk
from tkinter import messagebox
import mysql.connector

def delete_account(email):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="asas@d24",
            database="login_authentication"
        )

        cursor = connection.cursor()

        query = "DELETE FROM users WHERE email=%s"
        cursor.execute(query, (email,))

        connection.commit()

        messagebox.showinfo("Success", "Account deleted successfully!")

        cursor.close()
        connection.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Error", str(err))


def open_delete_account(email):
    window = tk.Tk()
    window.title("Delete Account")
    window.geometry("400x200")

    tk.Label(
        window,
        text="Are you sure you want to delete your account?"
    ).pack(pady=20)

    tk.Button(
        window,
        text="Delete Account",
        command=lambda: delete_account(email)
    ).pack(pady=20)

    window.mainloop()