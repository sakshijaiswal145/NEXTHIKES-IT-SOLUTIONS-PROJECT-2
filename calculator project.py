import tkinter as tk
import math
import cmath

# Global memory storage for scientific calculator (multiple slots)
memory_slots = {}

def click(event):
    text = event.widget.cget("text")
    try:
        # Trigonometric, exponential, logarithmic functions
        if text in ("sin", "cos", "tan", "sinh", "cosh", "tanh", "asin", "acos", "atan", "exp", "log", "log10", "log2", "sqrt", "pow", "abs", "phase"):
            value = float(entry_var.get())
            if text == "sin":
                entry_var.set(str(math.sin(math.radians(value))))
            elif text == "cos":
                entry_var.set(str(math.cos(math.radians(value))))
            # ... (Add other function cases similarly)

        # Factorial, permutations, combinations
        elif text == "fact":
            entry_var.set(str(math.factorial(int(entry_var.get()))))
        elif text == "perm":
            n, r = map(int, entry_var.get().split(","))
            entry_var.set(str(math.perm(n, r)))
        elif text == "comb":
            n, r = map(int, entry_var.get().split(","))
            entry_var.set(str(math.comb(n, r)))

        # Complex number support
        elif text == "abs":
            entry_var.set(str(abs(complex(entry_var.get()))))
        elif text == "phase":
            entry_var.set(str(cmath.phase(complex(entry_var.get()))))

        # Constants
        elif text == "π":
            entry_var.set(str(math.pi))
        elif text == "e":
            entry_var.set(str(math.e))

        # Memory features
        elif text == "M+":
            memory_slots["M"] = float(entry_var.get())
        elif text == "MR":
            entry_var.set(str(memory_slots.get("M", "")))
        elif text == "MC":
            memory_slots["M"] = 0

        # Clear, equals, and basic operations
        elif text == "C":
            entry_var.set("")
        elif text == "AC":
            entry_var.set("")  # Clears all (for simple apps, same as C; can be expanded for more complex apps)
            global memory
            memory = ""        # If using additional variables, reset them here
        elif text == "=":
            result = str(eval(entry_var.get()))
            entry_var.set(result)
        else:
            entry_var.set(entry_var.get() + text)

    except Exception as e:
        entry_var.set("Error")

root = tk.Tk()
root.title("Advanced Scientific Calculator")
entry_var = tk.StringVar()
entry = tk.Entry(root, textvar=entry_var, font="Arial 24 bold", justify='right')
entry.grid(row=0, column=0, columnspan=6)

buttons = [
    "7", "8", "9", "/", "sqrt", "pow",
    "4", "5", "6", "*", "sin", "cos",
    "1", "2", "3", "-", "tan", "log10",
    "0", ".", "=", "+", "exp", "log",
    "π", "e", "fact", "comb", "perm", "abs",
    "(", ")", "M+", "MR", "MC", "C", "AC"
]

row, col = 1, 0
for button in buttons:
    btn = tk.Button(root, text=button, font="Arial 16", height=2, width=6)
    btn.grid(row=row, column=col, padx=2, pady=2)
    btn.bind("<Button-1>", click)
    col += 1
    if col > 5:
        col = 0
        row += 1

root.mainloop()