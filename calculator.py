import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.geometry("370x615")
root.resizable(False, False)
root.configure(bg="#f0f0f0")
entry1=tk.Entry(root, font=("bold",20),bg="#92EE8A",fg="#000000",bd=0,justify="right")
entry1.grid(row=0,column=0,columnspan=4,pady=12,padx=12,ipady=10)
buttons=["7","8","9","/",
         "4","5","6","*",
         "1","2","3","-",
         "0",".","√","+",
         "%","x²","="]
         
def press(num):
    entry1.insert(tk.END, num)
def backspace():
    entry1.delete(len(entry1.get()) - 1, tk.END)
def square_root():
    try:
        value = float(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(0, math.sqrt(value))
    except:
        entry1.delete(0, tk.END)
        entry1.insert(0, "Error")

def square():
    try:
        value = float(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(0, value ** 2)
    except:
        entry1.delete(0, tk.END)
        entry1.insert(0, "Error")

def percentage():
    try:
        value = float(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(0, value / 100)
    except:
        entry1.delete(0, tk.END)
        entry1.insert(0, "Error")

def cal():
    try:
        res=eval(entry1.get())
        entry1.delete(0,tk.END)
        entry1.insert(0, res)
    except:
        entry1.delete(0,tk.END)
        entry1.insert(0, "Error")
r=1
c=0
for button in buttons:
    if button == "=":
        cmd = cal
    elif button == "√":
        cmd = square_root
    elif button == "x²":
        cmd = square
    elif button == "%":
        cmd = percentage
    else:
        cmd = lambda x=button: press(x)
    tk.Button(root, text=button,font=("bold",20), width=5, height=2, bg="#e0e0e0" if button in ["=", "√", "/", "*", "-", "+" ,"%","x²"] else "#4fc4de", 
              fg="black", bd=0, command=cmd).grid(row=r, column=c,columnspan=1, padx=2, pady=2)
    c+=1
    if c==4:
        c=0
        r+=1
tk.Button(root,text="Clear",font=("bold",20), width=11, height=2, bg="#ff6666", fg="black", bd=0,
          command=lambda:entry1.delete(0,tk.END)).grid(row=r+1,column=0,columnspan=2,padx=2,pady=2)
tk.Button(root,text="⌫",command=backspace,font=("Arial", 14),width=7,height=3,
    bg="orange",fg="white").grid(row=r, column=c, columnspan=2, padx=2, pady=2)
root.mainloop()