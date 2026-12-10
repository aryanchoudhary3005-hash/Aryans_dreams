import tkinter as tk

def add_number():
    try:
        a = float(entry1.get())
        b = float(entry2.get())

        result_label.configure(text = str(a+b))
    except:
        result_label.configure(text = "Enter VAlid values")

root = tk.Tk()

root.title("Calculator")

tk.Label(root, text="Number 1:").grid(row=0, column=0)
entry1 = tk.Entry(root)
entry1.grid(row=0, column=1)


tk.Label(root, text="Number 2:").grid(row=1, column=0)
entry2 = tk.Entry(root)
entry2.grid(row=1, column=1)

tk.Button(root,text="Click Here",command=add_number).grid(row=2,column=0,columnspan=2)

result_label = tk.Label(root, text="Result: ")
result_label.grid(row=3, column=0, columnspan=2)


root.mainloop()