#CALCULATOR BY GUI
import tkinter as tk

def button_click(item):
    current_text = entry_field.get()
    entry_field.delete(0, tk.END)
    entry_field.insert(tk.END, current_text + str(item))

def button_clear():
    entry_field.delete(0, tk.END)

def button_equal():
    try:
        result = str(eval(entry_field.get()))
        entry_field.delete(0, tk.END)
        entry_field.insert(tk.END, result)
    except Exception as e:
        entry_field.delete(0, tk.END)
        entry_field.insert(tk.END, "Error")

window = tk.Tk()
window.title("Calculator")
window.geometry("400x500")
window.configure(bg="black")

entry_field = tk.Entry(window, font=("Arial", 20), bd=10, insertwidth=2, width=14, borderwidth=4, justify="right")
entry_field.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

buttons = [
    '1', '2', '3', '+',
    '4', '5', '6', '-',
    '7', '8', '9', '*',
    '/', '0', 'Clear', '='
]

row_val = 1
col_val = 0

for button in buttons:
    if button == "Clear":
        tk.Button(window, text=button, width=10, height=3, command=button_clear, bg="purple", fg="white").grid(row=row_val, column=col_val, padx=10, pady=10)
    elif button == "=":
        tk.Button(window, text=button, width=10, height=3, command=button_equal, bg="purple", fg="white").grid(row=row_val, column=col_val, padx=10, pady=10)
    else:
        tk.Button(window, text=button, width=10, height=3, command=lambda button=button: button_click(button), bg="purple", fg="white").grid(row=row_val, column=col_val, padx=10, pady=10)
    
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

window.mainloop()
