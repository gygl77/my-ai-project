import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np
import cmath

def solve_quadratic():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())
        
        if a == 0:
            messagebox.showerror("Ошибка", "Коэффициент 'a' не может быть равен нулю!")
            return
            
        D = b**2 - 4*a*c
        result_text = f"Дискриминант D = {D}\n"
        
        if D > 0:
            x1 = (-b + cmath.sqrt(D)) / (2*a)
            x2 = (-b - cmath.sqrt(D)) / (2*a)
            result_text += f"Корни: x1 = {x1.real:.2f}, x2 = {x2.real:.2f}"
        elif D == 0:
            x = -b / (2*a)
            result_text += f"Корень: x = {x:.2f}"
        else:
            x1 = (-b + cmath.sqrt(D)) / (2*a)
            x2 = (-b - cmath.sqrt(D)) / (2*a)
            result_text += f"Комплексные корни:\n x1 = {x1}\n x2 = {x2}"
            
        label_result.config(text=result_text)
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректные числа!")

def plot_graph():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())
        
        x = np.linspace(-10, 10, 400)
        y = a*x**2 + b*x + c
        
        plt.figure(figsize=(6, 4))
        plt.plot(x, y, label=f'{a}x² + {b}x + {c}')
        plt.axhline(0, color='black', linewidth=1)
        plt.axvline(0, color='black', linewidth=1)
        plt.grid(True)
        plt.legend()
        plt.title('График квадратичной функции')
        plt.show()
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректные числа!")

# GUI
root = tk.Tk()
root.title("Калькулятор квадратных уравнений")
root.geometry("350x400")

tk.Label(root, text="Введите коэффициенты:").pack(pady=10)

tk.Label(root, text="a =").pack()
entry_a = tk.Entry(root)
entry_a.pack()

tk.Label(root, text="b =").pack()
entry_b = tk.Entry(root)
entry_b.pack()

tk.Label(root, text="c =").pack()
entry_c = tk.Entry(root)
entry_c.pack()

tk.Button(root, text="Решить", command=solve_quadratic).pack(pady=5)
tk.Button(root, text="Показать график", command=plot_graph).pack(pady=5)

label_result = tk.Label(root, text="", font=("Arial", 10))
label_result.pack(pady=10)

root.mainloop()
