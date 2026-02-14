import tkinter as tk

# ----- State -----
# variables here

# ----- Functions -----
def action():
    pass

# ----- Window -----
root = tk.Tk()
root.title("My App")
root.geometry("400x300")

# ----- Widgets -----
label = tk.Label(root, text="Hello")
label.pack(pady=10)

button = tk.Button(root, text="Click", command=action)
button.pack(pady=5)

# ----- Start App -----
root.mainloop()
