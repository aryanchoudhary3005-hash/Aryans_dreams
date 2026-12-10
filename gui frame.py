import tkinter as tk

root = tk.Tk()
root.geometry("500x500")


top_frame = tk.Frame(root,bg="white")
top_frame.pack()
tk.Label(top_frame,text="Header Section").pack()








bottom_frame = tk.Frame(root,bg="white")
bottom_frame.pack()
tk.Label(bottom_frame,text="College Section").pack(side="left")
tk.Button(bottom_frame, text="OK").pack(side="left")
tk.Button(bottom_frame, text="Cancel").pack(side="left")


root.mainloop()