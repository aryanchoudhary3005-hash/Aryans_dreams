import tkinter as tk

root = tk.Tk()

root.geometry("400x400")

label = tk.Label(root,text="Enter Name").grid(row=0,column=0, padx=15 ,pady=15)
text = tk.Entry(root).grid(row=0,column=1,padx=15 ,pady=15)

label2 = tk.Label(root,text="Enter Email").grid(row=1,column=0, padx=15 ,pady=15)
text2 = tk.Entry(root).grid(row=1,column=1,padx=15 ,pady=15)

label3 = tk.Label(root,text="Choose Gender").grid(row=2,column=0, padx=15 ,pady=15)
radio = tk.Radiobutton(root, value=1,text="Male").grid(row=2,column=1,padx=15 ,pady=15)
radio2 = tk.Radiobutton(root,value=2,text="Female").grid(row=2,column=2,padx=15 ,pady=15)

label4 = tk.Label(root,text="Choose College").grid(row=3,column=0, padx=15 ,pady=15)

listbox=tk.Listbox(root)
for college in ["IIT","MSU","GIGA"]:
        listbox.insert(tk.END,college)
listbox.grid(row=4,column=1,padx=1 ,pady=1)


btn = tk.Button(root,text="Click Here").grid(row=5,column=1,padx=1 ,pady=1)
root.mainloop()