import tkinter as tk

root = tk.Tk()
root.title("آلة حاسبة")
root.geometry("350x500")
root.resizable(False, False)

# شاشة العرض
entry = tk.Entry(root, font=("Arial", 22), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

# دوال
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "خطأ")

# إطار الأزرار
frame = tk.Frame(root)
frame.pack()

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "+", "="
]

row = 0
col = 0

for button in buttons:
    if button == "=":
        tk.Button(frame, text=button, width=7, height=3,
                  bg="green", fg="white",
                  command=calculate).grid(row=row, column=col)
    else:
        tk.Button(frame, text=button, width=7, height=3,
                  command=lambda b=button: click(b)).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

# أزرار إضافية
tk.Button(root, text="C", bg="red", fg="white",
          command=clear).pack(fill="both", padx=10, pady=5)

tk.Button(root, text="⌫",
          command=backspace).pack(fill="both", padx=10, pady=5)

root.mainloop()