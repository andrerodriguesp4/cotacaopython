from tkinter import *
from tkinter import ttk
from getCotacao import *

dolar = 0

def Update():
    global dolar
    dolar = getCotacao()
    labelDolar.config(text=f"Dollar: {dolar:.2f}")


root = Tk()
root.geometry("300x300")


frm = ttk.Frame(root, padding=10)
frm.grid()
labelDolar = ttk.Label(frm, text=f"Dollar: {dolar:.2f}")
labelDolar.grid(column=0, row=0)
ttk.Button(frm, text="Refresh", command=Update).grid(column=1, row=0)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=0, row=1)

root.mainloop()