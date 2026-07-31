import tkinter as tk
from tkinter import messagebox

def admin_login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "admin123":
        messagebox.showinfo("Login", "Admin Login Successful")
        window.destroy()
        import admin
    else:
        messagebox.showerror("Login", "Invalid Admin Details")


window = tk.Tk()
window.title("Admin Login")
window.geometry("400x300")

tk.Label(window, text="Admin Username").pack(pady=10)
username_entry = tk.Entry(window)
username_entry.pack()

tk.Label(window, text="Admin Password").pack(pady=10)
password_entry = tk.Entry(window, show="*")
password_entry.pack()

tk.Button(
    window,
    text="Login",
    command=admin_login
).pack(pady=20)

window.mainloop()