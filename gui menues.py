import tkinter as tk
from hmac import new

root = tk.Tk()

root.geometry("500x500")

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)


file_menue = tk.Menu(menu_bar, tearoff=0)
file_menue.add_command(label="New")
file_menue.add_command(label="Open")
file_menue.add_command(label="Save")
file_menue.add_separator()
file_menue.add_cascade(label="Exit",menu=root.quit)

menu_bar.add_cascade(label="File",menu=file_menue)


view_menue = tk.Menu(menu_bar,tearoff=0)
view_menue.add_command(label="View")
menu_bar.add_cascade(label="View",menu=view_menue)



root.mainloop()