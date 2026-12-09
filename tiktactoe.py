from tkinter import *
import random

window = Tk()
window.title("tiktactoe")
window.geometry("500x500")
window.configure(bg="white")


i = 0

def b1():
    global i
    if select1.cget("text") == "":
        select1.configure(text = "X")
        i += 1
        ai()

        
def b2():
    global i
    if select2.cget("text") == "":
        select2.configure(text = "X")
        i += 1
        ai()

    
def b3():
    global i
    if select3.cget("text") == "":
        select3.configure(text = "X")
        i += 1
        ai()
        
        
def b4():
    global i
    if select4.cget("text") == "":
        select4.configure(text = "X")
        i += 1
        ai()

        
def b5():
    global i
    if select5.cget("text") == "":
        select5.configure(text = "X")
        i += 1
        ai()


def b6():
    global i
    if select6.cget("text") == "":
        select6.configure(text = "X")
        i += 1
        ai()

    
def b7():
    global i
    if select7.cget("text") == "":
        select7.configure(text = "X")
        i += 1
        ai()

    
    
def b8():
    global i
    if select8.cget("text") == "":
        select8.configure(text = "X")
        i += 1
        ai()

        
def b9():
    global i
    if select9.cget("text") == "":
        select9.configure(text = "X")
        i += 1
        ai()

    
def ai():
    global i
    if i < 9:  
        aichoice = random.choice(p)
        while aichoice.cget("text") != "":
            aichoice = random.choice(p)
        aichoice.configure(text = "O")
        i += 1

def winner():
    if select1.cget("text")==select2.cget("text")==select3.cget("text")!="":
        print(select1.cget("text")+" wins")
    


select1 = Button(window,text="",width=15,height=7 , command = b1)
select1.grid(row=0,column=0)

select2 = Button(window,text="",width=15,height=7 , command = b2)
select2.grid(row=0,column=1)


select3 = Button(window,text="",width=15,height=7 , command = b3)
select3.grid(row=0,column=2)


select4 = Button(window,text="",width=15,height=7 , command = b4)
select4.grid(row=1,column=0)

select5 = Button(window,text="",width=15,height=7 , command = b5)
select5.grid(row=1,column=1)

select6 = Button(window,text="",width=15,height=7 , command = b6)
select6.grid(row=1,column=2)

select7 = Button(window,text="",width=15,height=7 , command = b7)
select7.grid(row=2,column=0)

select8 = Button(window,text="",width=15,height=7 , command = b8)
select8.grid(row=2,column=1)

select9 = Button(window,text="",width=15,height=7 , command = b9)
select9.grid(row=2,column=2)


p=[select1,select2,select3,select4,select5,select6,select7,select8,select9]






window.mainloop()