import tkinter as tk

def show_name():
    name = entry.get()
    label.config(text=f"Hello {name} 👋")

root = tk.Tk()
root.title("Input Example")
root.geometry("400x200")
label=tk.Label(root,text="Write your name")
label.pack(pady=30)
entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="Submit", command=show_name)
button.pack()

label = tk.Label(root, text="")
label.pack(pady=10)

root.mainloop()
