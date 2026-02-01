
# =====================
# Calculator Functions
# =====================

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error"
    return a / b
def power(a, b):
    return a ** b              
 

# ---------------------
# Simple Tkinter GUI
# ---------------------
if __name__ == "__main__":
    try:
        import tkinter as tk
        from tkinter import font
    except Exception as e:
        print("Tkinter not available:", e)
        raise

    expr = ['']

    def safe_eval(expression: str):
        # allow only digits, operators, dot, parentheses and spaces
        allowed = set("0123456789+-*/(). ^")
        if not set(expression) <= allowed:
            return "Error"
        expression = expression.replace('^', '**')
        try:
            # evaluate in restricted environment
            result = eval(expression, { }, {})
            return result
        except Exception:
            return "Error"

    def on_button(ch):
        expr[0] += str(ch)
        display_var.set(expr[0])

    def clear():
        expr[0] = ""
        display_var.set("")

    def backspace():
        expr[0] = expr[0][:-1]
        display_var.set(expr[0])

    def calculate():
        res = safe_eval(expr[0])
        expr[0] = str(res)
        display_var.set(expr[0])

    root = tk.Tk()
    root.title("آلة حاسبة")
    root.resizable(False, False)

    display_var = tk.StringVar()
    display = tk.Entry(root, textvariable=display_var, justify='right', font=(None, 20), bd=6, relief='sunken')
    display.grid(row=0, column=0, columnspan=4, padx=6, pady=6, sticky='we')

    btn_specs = [
        ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
        ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
        ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
        ('0', 4, 0), ('.', 4, 1), ('^', 4, 2), ('+', 4, 3),
    ]

    for (txt, r, c) in btn_specs:
        b = tk.Button(root, text=txt, width=5, height=2, font=(None, 16),
                      command=lambda t=txt: on_button(t))
        b.grid(row=r, column=c, padx=4, pady=4)

    eq = tk.Button(root, text='=', width=5, height=2, font=(None, 16), command=calculate)
    eq.grid(row=5, column=3, padx=4, pady=4)

    clr = tk.Button(root, text='C', width=5, height=2, font=(None, 16), command=clear)
    clr.grid(row=5, column=0, padx=4, pady=4)

    bck = tk.Button(root, text='⌫', width=5, height=2, font=(None, 16), command=backspace)
    bck.grid(row=5, column=1, padx=4, pady=4)

    # make layout compact
    for i in range(4):
        root.grid_columnconfigure(i, weight=1)

    root.mainloop()