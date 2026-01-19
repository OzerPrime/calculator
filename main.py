import tkinter as tk
import math

expression = ""

def update_display(value):
    global expression
    expression += str(value)
    display.set(expression)

def clear():
    global expression
    expression = ""
    display.set("")

def calculate():
    global expression
    try:
        result = eval(expression)
        expression = str(result)
        display.set(expression)
    except:
        display.set("Error")
        expression = ""

def square_root():
    global expression
    try:
        result = math.sqrt(float(expression))
        expression = str(result)
        display.set(expression)
    except:
        display.set("Error")
        expression = ""

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("320x420")
root.resizable(False, False)

display = tk.StringVar()
entry = tk.Entry(root, textvariable=display, font=("Arial", 20), justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = [
    ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
    ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
    ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
    ("0", 3, 0), (".", 3, 1), ("%", 3, 2), ("+", 3, 3),
    ("C", 4, 0), ("√", 4, 1), ("=", 4, 2)
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(frame, text=text, width=10, height=2, command=calculate)
        btn.grid(row=row, column=col, columnspan=2, sticky="nsew")
    elif text == "C":
        btn = tk.Button(frame, text=text, width=5, height=2, command=clear)
        btn.grid(row=row, column=col)
    elif text == "√":
        btn = tk.Button(frame, text=text, width=5, height=2, command=square_root)
        btn.grid(row=row, column=col)
    else:
        btn = tk.Button(frame, text=text, width=5, height=2, command=lambda t=text: update_display(t))
        btn.grid(row=row, column=col)

root.mainloop()
