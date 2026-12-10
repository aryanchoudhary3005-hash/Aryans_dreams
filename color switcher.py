import tkinter as tk

def change_color(color):
    root.config(bg=color)

root = tk.Tk()
root.title("Color Switcher")
root.geometry("250x150")

for color in ["red","blue","green","yellow"]:
    btn = tk.Button(root,text=color, bg=color,command=lambda c=color: change_color(c)).pack(side="left", expand=True)

root.mainloop()

