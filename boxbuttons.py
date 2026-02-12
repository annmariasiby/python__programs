import tkinter as tk
root=tk.Tk()
root.title("My first tkinter")
root.geometry("400x300")
label = tk.Label(root, text="Hello Mariat! 👋", font=("Arial", 16))
label.pack(pady=150)
root.mainloop()