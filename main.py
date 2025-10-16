import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    result_label.config(text=password)

root = tk.Tk()
root.title("Random Password Generator")

tk.Label(root, text="Enter Password Length:").grid(row=0, column=0, padx=10, pady=10)
length_entry = tk.Entry(root)
length_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Button(root, text="Generate", command=generate_password).grid(row=1, column=0, columnspan=2, pady=10)
result_label = tk.Label(root, text="")
result_label.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
