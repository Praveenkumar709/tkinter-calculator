import tkinter as tk

# Create window
root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(True, False)

# Entry widget
entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    fg="dark grey",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

# Functions
def press(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button values
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

# Create buttons
row = 1
col = 0
for b in buttons:
    cmd = calculate if b == "=" else lambda x=b: press(x)
    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Segoe UI", 14),
        width=5,
        height=2,
        bg="orange" if b in "+-*/=" else "darkgrey",
        fg="white",
        bd=0
    ).grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col == 4:
        col = 0
        row += 1

# Clear button
tk.Button(
    root,
    text="C",
    command=clear,
    font=("Segoe UI", 14),
    width=22,
    height=2,
    bg="red",
    fg="white",
    bd=0
).grid(row=row, column=0, columnspan=4, padx=6, pady=6)

# Run app
root.mainloop()
