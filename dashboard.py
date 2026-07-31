import tkinter as tk

def open_dashboard(name, email):
    window = tk.Tk()
    window.title("Dashboard")
    window.geometry("400x300")

    tk.Label(
        window,
        text="Welcome to Dashboard",
        font=("Arial", 16)
    ).pack(pady=20)

    tk.Label(
        window,
        text=f"Name: {name}",
        font=("Arial", 12)
    ).pack(pady=10)

    tk.Label(
        window,
        text=f"Email: {email}",
        font=("Arial", 12)
    ).pack(pady=10)

    def update_profile():
        import update_profile
        update_profile.open_update_profile(name, email)

    tk.Button(
        window,
        text="Update Profile",
        command=update_profile
    ).pack(pady=10)

    def change_password():
        import change_password
        change_password.open_change_password(email)

    tk.Button(
        window,
        text="Change Password",
        command=change_password
    ).pack(pady=10)

    def delete_account():
        import delete_account
        delete_account.open_delete_account(email)

    tk.Button(
        window,
        text="Delete Account",
        command=delete_account
    ).pack(pady=10)

    def logout():
        window.destroy()
        import login

    tk.Button(
        window,
        text="Logout",
        command=logout
    ).pack(pady=10)

    window.mainloop()