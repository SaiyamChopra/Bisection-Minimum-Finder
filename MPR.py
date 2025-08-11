# 2*sin(x) - 2*(1/x) + ln(x) -1

import tkinter as tk
from tkinter import messagebox
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def evaluate_function(func_str, x_val):
    try:
        func_str = func_str.replace("ln", "log")
        safe_dict = {
            "x": x_val,
            "math": math,
            "sin": math.sin, "cos": math.cos, "tan": math.tan,
            "asin": math.asin, "acos": math.acos, "atan": math.atan,
            "cosec": lambda x: 1 / math.sin(x) if x != 0 else float('inf'),
            "sec": lambda x: 1 / math.cos(x) if x != 0 else float('inf'),
            "cot": lambda x: 1 / math.tan(x) if x != 0 else float('inf'),
            "acosec": lambda x: math.asin(1 / x) if abs(x) >= 1 else None,
            "asec": lambda x: math.acos(1 / x) if abs(x) >= 1 else None,
            "acot": lambda x: math.atan(1 / x) if x != 0 else math.pi / 2,
            "exp": math.exp, "log": math.log, "sqrt": math.sqrt
        }
        return eval(func_str, {"_builtins_": None}, safe_dict)
    except Exception as e:
        return None

def finder_method(func_str, a, b, tol=1e-5, max_iter=10000):
    try:
        phi = (1 + math.sqrt(5)) / 2 
        for _ in range(max_iter):
            c1 = b - (b - a) / phi
            c2 = a + (b - a) / phi
            f_c1 = evaluate_function(func_str, c1)
            f_c2 = evaluate_function(func_str, c2)
            if f_c1 is None or f_c2 is None:
                return None, "Invalid function input."
            if abs(b - a) < tol:
                min_x = (a + b) / 2
                min_f = evaluate_function(func_str, min_x)
                return min_x, None
            if f_c1 < f_c2:
                b = c2
            else:
                a = c1
        min_x = (a + b) / 2
        min_f = evaluate_function(func_str, min_x)
        return min_x, None
    except Exception as e:
        return None, str(e)


def solve():
    try:
        expr = entry_func.get()
        a = float(entry_a.get())
        b = float(entry_b.get())
        minimum1, error = finder_method(expr, a, b)
        if error:
            messagebox.showerror("Error", error)
        else:
           # result_label.config(text=f"Minimum found at x = {minimum1:.5f}")
            result_label.config(text=f"Minimum found at x = {minimum1:.5f}, y = f(x) = {evaluate_function(expr, minimum1):.5f}")
            plot_function(expr, a, b, minimum1)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def plot_function(func_str, a, b, minimum1):
    x_vals = [a + (b - a) * i / 100 for i in range(101)]
    y_vals = [evaluate_function(func_str, x) for x in x_vals]
    fig, ax = plt.subplots(facecolor='white')
    ax.plot(x_vals, y_vals, color='blue', label=f"f(x) = {func_str}")
    ax.axvline(minimum1, color='red', linestyle='--', label=f"Minimum at x={minimum1:.5f}")
    ax.axhline(0, color='red', linewidth=1.5)
    ax.set_xlabel('x', color='red')
    ax.set_ylabel('f(x)', color='black')
    ax.tick_params(axis='x', colors='red')
    ax.tick_params(axis='y', colors='black')
    ax.legend()
    ax.grid(color='#CCCCCC')
    for widget in plot_frame.winfo_children():
        widget.destroy()
    canvas = FigureCanvasTkAgg(fig, master=plot_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

def create_rounded_entry(parent):
    entry = tk.Entry(parent, bg='white', fg='black', relief='solid', borderwidth=1, justify='center', font=("Arial", 12))
    entry.pack(pady=5, ipadx=10, ipady=5)
    return entry

def insert_function(func_name):
    entry_func.insert(tk.END, func_name + "(")

minimum1 = tk.Tk()
minimum1.title("Bisection Method Solver")
minimum1.configure(bg='ghostwhite')

dashboard_frame = tk.Frame(minimum1, bg='ghostwhite')
dashboard_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

plot_frame = tk.Frame(minimum1, bg='white')
plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

tk.Label(dashboard_frame, text="Bisection Method Minimum Finder", bg='ghostwhite', fg='black', font=("Cambria", 19, "bold")).pack(pady=10)

tk.Label(dashboard_frame, text="Enter function f(x):", bg='ghostwhite', fg='black').pack()

entry_func = create_rounded_entry(dashboard_frame)

tk.Label(dashboard_frame, text="Enter interval a:", bg='ghostwhite', fg='black').pack()

entry_a = create_rounded_entry(dashboard_frame)

tk.Label(dashboard_frame, text="Enter interval b:", bg='ghostwhite', fg='black').pack()

entry_b = create_rounded_entry(dashboard_frame)

tk.Button(dashboard_frame, text="Solve", command=solve, bg='white', fg='black').pack()
result_label = tk.Label(dashboard_frame, text="", bg='ghostwhite', fg='black')
result_label.pack()

functions = [['sin', 'cos', 'tan'], ['cot', 'cosec', 'sec'], ['asin', 'acos', 'atan'], ['acot', 'acosec', 'asec'], ['log', 'ln', 'exp']]

button_frame = tk.Frame(dashboard_frame, bg='ghostwhite')
button_frame.pack(pady=10)

for row in functions:
    row_frame = tk.Frame(button_frame, bg='ghostwhite')
    row_frame.pack()
    for func in row:
        if func:
            tk.Button(row_frame, text=func, command=lambda f=func: insert_function(f), bg='white', fg='black', width=6).pack(side=tk.LEFT, padx=2, pady=2)

minimum1.mainloop()