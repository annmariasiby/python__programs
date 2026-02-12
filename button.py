import tkinter as tk

def say_hello():
    label.config(text="Button Clicked")

root = tk.Tk()
root.title("Button Example")
root.geometry("400x300")

label = tk.Label(root, text="Press the button", font=("Arial", 14))
label.pack(pady=20)

button = tk.Button(root, text="Click Me", command=say_hello)
button.pack()

root.mainloop()
