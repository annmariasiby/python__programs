import tkinter as tk

# function (DO NOT RENAME)
def check_fields(event=None):
    if name_entry.get() and id_entry.get() and pass_entry.get():
        submit_button.pack(pady=10)      # show button
    else:
        submit_button.pack_forget()      # hide button


# create window
root = tk.Tk()
root.title("Student Form")
root.geometry("300x250")

# Name
tk.Label(root, text="Student Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

# Student ID
tk.Label(root, text="Student ID").pack()
id_entry = tk.Entry(root)
id_entry.pack()

# Password (masked)
tk.Label(root, text="Password").pack()
pass_entry = tk.Entry(root, show="*")   # masked
pass_entry.pack()

# Submit button (NOT packed → hidden first)
submit_button = tk.Button(root, text="Submit")

# check while typing
name_entry.bind("<KeyRelease>", check_fields)
id_entry.bind("<KeyRelease>", check_fields)
pass_entry.bind("<KeyRelease>", check_fields)

root.mainloop()
