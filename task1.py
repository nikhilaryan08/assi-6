import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(str(entry.get())))
            entry_var.set(result)
        except:
            entry_var.set("Error")
    elif text == "C":
        entry_var.set("")
    else:
        entry_var.set(entry.get() + text)

# Create main window
root = tk.Tk()
root.geometry("300x400")
root.title("Simple Calculator")

entry_var = tk.StringVar()
entry = tk.Entry(root, textvar=entry_var, font="Arial 20")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

# Button frame
btn_frame = tk.Frame(root)
btn_frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C"]
]

for row in buttons:
    f = tk.Frame(btn_frame)
    f.pack()
    for btn in row:
        b = tk.Button(f, text=btn, padx=20, pady=20, font="Arial 14")
        b.pack(side=tk.LEFT, padx=5, pady=5)
        b.bind("<Button-1>", click)

root.mainloop()
