import tkinter as tk
from tkinter import messagebox
import mysql.connector
def login():
    email = email_entry.get()
    password = password_entry.get()

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="asas@d24",
            database="login_authentication"
        )

        cursor = connection.cursor()

        query = "SELECT * FROM users WHERE email=%s AND password=%s"
        values = (email, password)

        cursor.execute(query, values)
        result = cursor.fetchone()
        if result:
            messagebox.showinfo("Login", "Login successful")
            window.destroy()

            import dashboard
            dashboard.open_dashboard(result[1], result[2])
        else:
            messagebox.showerror("Login", "Invalid email or password")

        cursor.close()
        connection.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))
window = tk.Tk()
window.title("Login System")
window.geometry("400x300")

tk.Label(window, text="Email").pack()
email_entry = tk.Entry(window)
email_entry.pack()

tk.Label(window, text="Password").pack()
password_entry = tk.Entry(window, show="*")
password_entry.pack()

tk.Button(window, text="Login", command=login).pack(pady=20)

window.mainloop()