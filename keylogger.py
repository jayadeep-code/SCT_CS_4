import tkinter as tk
import os

def key_pressed(event):
    key = event.keysym
    with open("keylog.txt", "a") as file:
        file.write(key + " ")
    log_label.config(text="Key logged: " + key)
file_location = os.path.abspath("keylog.txt")
print("Keylog file location:", file_location)

window = tk.Tk()
window.title("Keylogger Demonstration")
window.geometry("500x300")

title = tk.Label(
    window,
    text="Basic Keylogger Demonstration",
    font=("Arial", 16)
)
title.pack(pady=20)
instruction = tk.Label(
    window,
    text="Click the box and type something:"
)
instruction.pack()
text_box = tk.Text(window, height=8, width=50)
text_box.pack(pady=10)
log_label = tk.Label(
    window,
    text="Waiting for keystroke..."
)
log_label.pack()
text_box.bind("<KeyPress>", key_pressed)
window.mainloop()