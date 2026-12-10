import tkinter as tk

root = tk.Tk() # step 1 cretate root object for window.

root.title("First APP")

root.adderrorinfo("480x680")

lable = tk.Label(root,text="Hello World")

lable.pack()

root.mainloop()
