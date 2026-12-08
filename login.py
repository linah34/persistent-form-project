import tkinter as tk
import security
import data_model
from main import MainWindow

root = tk.Tk()
root.title("Login")

login_frame = tk.Frame(root)
login_frame.pack()


db = data_model.SQLModel()
current_user_id = None


def open_main_window():
    login_frame.destroy()

    MainWindow(root, db, current_user_id)

def handle_login():
    global current_user_id

    username = username_entry.get().strip()
    password = password_entry.get()

    #Check if fields are empty
    if not username or not password:
        message_label.config(text="Please fill in both fields.", fg="red")
        return

    #Look for the username in the database
    user = db.get_user(username)

    if user is None:
        #Create a new user
        password_hash = security.hash_password(password)
        user_id = db.add_user(username, password_hash)

        if user_id is None:
            message_label.config(text="Username already exists.", fg="red")
            return

        current_user_id = user_id
        open_main_window()
        return

    #Check the password for an existing user
    stored_hash = user[2]

    if not security.verify_password(password, stored_hash):
        message_label.config(text="Invalid username or password.", fg="red")
        return

    current_user_id = user[0]
    open_main_window()
    

#Title
title_label = tk.Label(login_frame, text="Welcome", font=("Arial", 16))
title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10))

#Username label and entry box
username_label = tk.Label(login_frame, text="Username")
username_label.grid(row=1, column=0, padx=(20, 5), pady=10, sticky="e")

username_entry = tk.Entry(login_frame, width=24)
username_entry.grid(row=1, column=1, padx=(5, 20), pady=10)

#Password label and entry box
password_label = tk.Label(login_frame, text="Password")
password_label.grid(row=2, column=0, padx=(20, 5), pady=10, sticky="e")

password_entry = tk.Entry(login_frame, width=24, show="*")
password_entry.grid(row=2, column=1, padx=(5, 20), pady=10)

#Login button
login_button = tk.Button(login_frame, text="Login", command=handle_login)
login_button.grid(row=3, column=0, columnspan=2, padx=20, pady=(10, 5))

#Empty message label
message_label = tk.Label(login_frame, text="", fg="red")
message_label.grid(row=4, column=0, columnspan=2, padx=20, pady=(0, 15))


root.mainloop()
