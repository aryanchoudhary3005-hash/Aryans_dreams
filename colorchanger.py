import tkinter as tk
def change(c):
    r.config(bg=c)
r=tk.Tk()
r.title("Color Switcher")
r.geometry("250x150")
for c in ["blue","orange","yellow","black"]:
    b=tk.Button(r,text=c,bg=c,command=lambda c=c:change(c)).pack(side="left",expand=True)
r.mainloop()