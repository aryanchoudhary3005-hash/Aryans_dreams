
'''def on_click():
    l.config(text="Button was clicked")

r=tk.Tk()
r.title("scribe of sophotowaro")
r.geometry("440x440")
l=tk.Label(r,text="welcome",font=("Arial",14))
l.pack(pady=10)
button=tk.Button(r,text="click",command=on_click)
button.pack(pady=5)
r.mainloop()
r=tk.Tk()
r.geometry("400x400")
label=tk.Label(r,text="Name:",font=("Arial",14),fg="blue")
label.pack()
text=tk.Entry(r,width=30,font=("Arial",24),fg="blue")
text.pack()
choice=tk.StringVar(r,value="A")
tk.Radiobutton(r,text="option A",variable=choice,value="A").pack()
tk.Radiobutton(r,text="option B",variable=choice,value="B").pack()
listbox=tk.Listbox(r)
for college in ["IIT","MSU","GIGA"]:
        listbox.insert(tk.END,college)
listbox.pack()

btn=tk.Button(r,text="click",bg="red")
btn.pack()'''

'''r.mainloop()
import tkinter as tk
r=tk.Tk()
l1=tk.Label(r,text="enter Name:").grid(row=0,column=0,padx=15,pady=15)
t1=tk.Entry(r).grid(row=0,column=1,padx=15,pady=15)
l2=tk.Label(r,text="enter ph.no.:").grid(row=1,column=0,padx=15,pady=15)
t2=tk.Entry(r).grid(row=1,column=1,padx=15,pady=15)
l3=tk.Label(r,text="enter gender:").grid(row=2,column=0,padx=15,pady=15)
r1=tk.Radiobutton(r,value=1,text="Male").grid(row=2,column=1,padx=15,pady=15)
r2=tk.Radiobutton(r,value=2,text="Female").grid(row=2,column=2,padx=15,pady=15)
listbox=tk.Listbox(r)
l4=tk.Label(r,text="enter college:").grid(row=3,column=0,padx=15,pady=15)
for JC in ["Keio GIGA","Sophia DGTech","TIU DBA","Kyoto uni"]:
        listbox.insert(tk.END,JC)
listbox.grid(row=3,column=1,padx=15,pady=15)
b1=tk.Button(r,text="OK",fg="black",bg="blue")
b1.grid(row=4,column=1,padx=15,pady=15)
r.mainloop()'''

import tkinter as tk
from hmac import new

r=tk.Tk()
r.geometry("400x400")

menuvar=tk.Menu(r)
r.config(menu=menuvar)
filemenu=tk.Menu(menuvar,tearoff=0)
filemenu.add_command(label="application")
filemenu.add_command(label="review application")
filemenu.add_command(label="alter and edit application")
filemenu.add_command(label="ok")
filemenu.add_separator()

filemenu.add_cascade(label="exit",menu=r.quit)
menuvar.add_cascade(label="file",menu=filemenu)
viewmenu=tk.Menu(menuvar,tearoff=0)
viewmenu.add_command(label="view")
menuvar.add_cascade(label="view",menu=viewmenu)
r.mainloop()