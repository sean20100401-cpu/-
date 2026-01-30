import tkinter as tk
from tkinter import messagebox
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# 定義未知數符號
x = sp.symbols('x')

def calculate_logic(mode):
    current = entry.get()
    try:
        if mode == "=":
            # 一般計算
            result = eval(current)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        
        elif mode == "diff":
            # 微分 (Derivative)
            expr = sp.sympify(current)
            result = sp.diff(expr, x)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
            
        elif mode == "int":
            # 積分 (Integral)
            expr = sp.sympify(current)
            result = sp.integrate(expr, x)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
            
        elif mode == "plot":
            # 繪圖 (Plotting)
            expr = sp.sympify(current)
            # 將 Sympy 表達式轉為可計算的函數
            f = sp.lambdify(x, expr, 'numpy')
            x_vals = np.linspace(-10, 10, 400)
            y_vals = f(x_vals)
            
            plt.figure(figsize=(6, 4))
            plt.plot(x_vals, y_vals, label=f"f(x) = {current}")
            plt.axhline(0, color='black', lw=1); plt.axvline(0, color='black', lw=1)
            plt.grid(True); plt.legend(); plt.show()

    except Exception as e:
        messagebox.showerror("錯誤", f"算式有誤或包含無效符號\n{e}")

# --- UI 介面設定 ---
root = tk.Tk()
root.title("Python 進階微積分繪圖計算機")

# 顯示框
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="flat", justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# 基礎按鈕排列
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '.', '+'
]

# 建立基礎按鈕
r, c = 1, 0
for btn in buttons:
    if btn == 'C':
        cmd = lambda: entry.delete(0, tk.END)
    else:
        cmd = lambda b=btn: entry.insert(tk.END, b)
    tk.Button(root, text=btn, width=5, height=2, command=cmd).grid(row=r, column=c, padx=2, pady=2)
    c += 1
    if c > 3: c = 0; r += 1

# --- 新增功能區 ---
special_btns = [
    ("等於 =", lambda: calculate_logic("=")),
    ("微分 dx", lambda: calculate_logic("diff")),
    ("積分 ∫", lambda: calculate_logic("int")),
    ("畫圖 Plot", lambda: calculate_logic("plot")),
    ("未知數 x", lambda: entry.insert(tk.END, 'x')),
    ("次方 **", lambda: entry.insert(tk.END, '**'))
]

# 排列特殊功能按鈕 (放在右側或下方)
sr, sc = 5, 0
for text, cmd in special_btns:
    tk.Button(root, text=text, width=12, height=2, bg="#e1f5fe", command=cmd).grid(row=sr, column=sc, columnspan=2, sticky="nsew", padx=2, pady=2)
    sc += 2
    if sc > 3: sc = 0; sr += 1

root.mainloop()