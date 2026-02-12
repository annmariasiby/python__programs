
import tkinter as tk

def  check_fields(event=None):
    if entry_name.get() and entry_id.get() and entry_password.get():
        submit_button.pack(pady=10)     
    else:
        submit_button.pack_forget()   

root = tk.Tk()
root.title("Student Information Form")

tk.Label(root, text="Student Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Password").pack()
entry_password = tk.Entry(root, show="*")
entry_password.pack()

submit_button = tk.Button(root, text="Submit")

submit_button.pack_forget()

entry_name.bind("<KeyRelease>", check_fields)
entry_id.bind("<KeyRelease>", check_fields)
entry_password.bind("<KeyRelease>", check_fields)


root.mainloop()