import tkinter as tk
from tkinter import ttk
import mysql.connector

def show_users():
    # Clear existing rows
    for row in table.get_children():
        table.delete(row)

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="asas@d24",
        database="login_authentication"
    )

    cursor = connection.cursor()

    cursor.execute("SELECT id, full_name, email FROM users")

    records = cursor.fetchall()

    for record in records:
        table.insert("", tk.END, values=record)

    cursor.close()
    connection.close()


def search_user():
    keyword = search_entry.get()

    # Clear existing rows
    for row in table.get_children():
        table.delete(row)

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="asas@d24",
        database="login_authentication"
    )

    cursor = connection.cursor()

    query = """
    SELECT id, full_name, email
    FROM users
    WHERE full_name LIKE %s OR email LIKE %s
    """

    value = ("%" + keyword + "%", "%" + keyword + "%")

    cursor.execute(query, value)

    records = cursor.fetchall()

    for record in records:
        table.insert("", tk.END, values=record)

    cursor.close()
    connection.close()


window = tk.Tk()
window.title("Admin Panel")
window.geometry("600x500")

tk.Label(
    window,
    text="Registered Users",
    font=("Arial", 16)
).pack(pady=10)

tk.Label(window, text="Search User").pack()

search_entry = tk.Entry(window, width=40)
search_entry.pack(pady=5)

tk.Button(
    window,
    text="Search",
    command=search_user
).pack(pady=5)

tk.Button(
    window,
    text="Show All Users",
    command=show_users
).pack(pady=5)

table = ttk.Treeview(
    window,
    columns=("ID", "Name", "Email"),
    show="headings"
)

table.heading("ID", text="ID")
table.heading("Name", text="Full Name")
table.heading("Email", text="Email")

table.pack(pady=20)

show_users()

window.mainloop()