import tkinter as tk
from tkinter import messagebox

root = tk.Tk()

messagebox.showinfo("Information","Taskcompletd")
messagebox.showwarning("Warning","Caution Read this carefully")
messagebox.showerror("Error 404","Enter correct values")

answer = messagebox.askyesnocancel("Confirm","Do YOu want to continue ? ")

root.mainloop()