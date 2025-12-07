import tkinter as tk

def clicked():
    label.config(text="You clicked the button!")

window = tk.Tk()
window.title("Button App")
window.geometry("300x200")

label = tk.Label(window, text="Click the button below")
label.pack(pady=20)

button = tk.Button(window, text="Click Me", command=clicked)
button.pack()

window.mainloop()
