'''import tkinter as tk
from tkinter import messagebox
r=tk.Tk()
messagebox.showinfo("info","you can do itt!!!!")
messagebox.showwarning("warning","the challenges will be fun")
messagebox.showerror("error","thats great")

answer=messagebox.askyesnocancel("confirm","Are you ready??!!")



r.mainloop()'''
import tkinter as tk

def addify():
   try:
       a = float(entry1.get())
       b = float(entry2.get())
       result_label.configure(text = str(a+b))
   except:
       result_label.configure(text="Enter valid value ")

r=tk.Tk()
r.title("calckifyer")

no1=tk.Label(r,text="no.").grid(row=0,column=0)
entry1=tk.Entry(r)
entry1.grid(row=0,column=1)

no2=tk.Label(r,text="another no.").grid(row=1,column=0)
entry2 = tk.Entry(r)
entry2.grid(row=1,column=1)

tk.Button(r,text="for results",command=addify).grid(row=2,column=0,columnspan=2)

result_label = tk.Label(r,text="results=")
result_label.grid(row=3,column=0,columnspan=2)

# result_label = tk.Label(r, text="Result: ")
# result_label.grid(row=3, column=0, columnspan=2)
r.mainloop()