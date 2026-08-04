import tkinter
from tkinter import *
from tkinter import Frame
from tkinter import messagebox
from tkinter import ttk

frm = Tk()
frm.geometry('1300x650+50+10')
frm.title("Tic Tac Toe")
frm.configure(bg='Cadet Blue')

bg1='Cadet Blue'
bg2='yellow'
bg3='gainsboro'
bg4='green'
pad=4
pa=10
fn = "Times 25 bold"
top = Frame(frm,bg=bg1, bd=10, pady=pad,height=100,relief=RIDGE)
top.pack(side=TOP)

main = Frame(frm,bg='lightblue', bd=10,pady=pad, width=1390,height=600,relief=RIDGE)
main.pack()

left = Frame(main,bg=bg1, bd=10, pady=pad,padx=pa,  width=750,height=500,relief=RIDGE)
left.pack(side=LEFT)

double = Frame(main,bg=bg1, bd=10, pady=pad, width=560, height=500,relief=RIDGE)
double.pack(side=RIGHT)

right2 = Frame(double,bg=bg1, bd=10, pady=pad, padx=pa, width=700,height=200,relief=RIDGE)
right2.pack(side=BOTTOM)

right1 = Frame(double,bg=bg1, bd=10, pady=pad, padx=pa, width=560,height=200,relief=RIDGE)
right1.pack(side=TOP)



lbl1 = Label(top,text = 'Welcome Mr.Jobs ',width=26,height=1, bg=bg1,fg='cornsilk',bd=21,justify=CENTER,font=('Perpetua Titling MT', 47,' bold'))
lbl1.pack()


playerx = IntVar()
playero = IntVar()
buttons = StringVar()

playerx.set(0)
playero.set(0)

sti = E+N
click = True


def checker(buttons):
    global click
    
    if buttons["text"] == " " and click == True:
        buttons["text"] = "X"
        click = False
        scoree()
    
    elif buttons["text"] == " " and click == False:
        buttons["text"] = "O"
        click = True
        scoree()



def scoree():
    if  b1["text"] == 'X' and b2["text"] == 'X' and b3["text"] == 'X':
        b1.configure(bg=bg2)
        b2.configure(bg=bg2)
        b3.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")

        
    if  b4["text"] == 'X' and b5["text"] == 'X' and b6["text"] == 'X':
        b4.configure(bg=bg2)
        b5.configure(bg=bg2)
        b6.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
                    
    if  b7["text"] == 'X' and b8["text"] == 'X' and b9["text"] == 'X':
        b7.configure(bg=bg2)
        b8.configure(bg=bg2)
        b9.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
                    
    if  b3["text"] == 'X' and b5["text"] == 'X' and b7["text"] == 'X':
        b3.configure(bg=bg2)
        b5.configure(bg=bg2)
        b7.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
        
    if  b1["text"] == 'X' and b5["text"] == 'X' and b9["text"] == 'X':
        b1.configure(bg=bg2)
        b5.configure(bg=bg2)
        b9.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
                    
    if  b1["text"] == 'X' and b4["text"] == 'X' and b7["text"] == 'X':
        b1.configure(bg=bg2)
        b4.configure(bg=bg2)
        b7.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
            
        
    if  b2["text"] == 'X' and b5["text"] == 'X' and b8["text"] == 'X':
        b2.configure(bg=bg2)
        b5.configure(bg=bg2)
        b8.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
                    
    if  b3["text"] == 'X' and b6["text"] == 'X' and b9["text"] == 'X':
        b3.configure(bg=bg2)
        b6.configure(bg=bg2)
        b9.configure(bg=bg2)
        n = float(playerx.get())
        score = n+1
        playerx.set(score)
        messagebox.showinfo("The Winner is X" , "You 've just won a game!")
                    
#===============================================================================

    if  b1["text"] == 'O' and b2["text"] == 'O' and b3["text"] == 'O':
        b1.configure(bg=bg4)
        b2.configure(bg=bg4)
        b3.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")

        
    if  b4["text"] == 'O' and b5["text"] == 'O' and b6["text"] == 'O':
        b4.configure(bg=bg4)
        b5.configure(bg=bg4)
        b6.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
                    
    if  b7["text"] == 'O' and b8["text"] == 'O' and b9["text"] == 'O':
        b7.configure(bg=bg4)
        b8.configure(bg=bg4)
        b9.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
                    
    if  b3["text"] == 'O' and b5["text"] == 'O' and b7["text"] == 'O':
        b3.configure(bg=bg4)
        b5.configure(bg=bg4)
        b7.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
        
    if  b1["text"] == 'O' and b5["text"] == 'O' and b9["text"] == 'O':
        b1.configure(bg=bg4)
        b5.configure(bg=bg4)
        b9.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
                    
    if  b1["text"] == 'O' and b4["text"] == 'O' and b7["text"] == 'O':
        b1.configure(bg=bg4)
        b4.configure(bg=bg4)
        b7.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
            
        
    if  b2["text"] == 'O' and b5["text"] == 'O' and b8["text"] == 'O':
        b2.configure(bg=bg4)
        b5.configure(bg=bg4)
        b8.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
                    
    if  b3["text"] == 'O' and b6["text"] == 'O' and b9["text"] == 'O':
        b3.configure(bg=bg4)
        b6.configure(bg=bg4)
        b9.configure(bg=bg4)
        n = float(playero.get())
        score = n+1
        playero.set(score)
        messagebox.showinfo("The Winner is O" , "You 've just won a game!")
                    






def reset():
    b1["text"]= ' '
    b2["text"]= ' '
    b3["text"]= ' '
    b4["text"]= ' '
    b5["text"]= ' '
    b6["text"]= ' ' 
    b7["text"]= ' '
    b8["text"]= ' '
    b9["text"]= ' '
    
    b1.configure(bg=bg3)
    b2.configure(bg=bg3)
    b3.configure(bg=bg3)
    b4.configure(bg=bg3)
    b5.configure(bg=bg3)
    b6.configure(bg=bg3)
    b7.configure(bg=bg3)
    b8.configure(bg=bg3)
    b9.configure(bg=bg3)


def newgam():
    
    b1["text"]= ' '
    b2["text"]= ' '
    b3["text"]= ' '
    b4["text"]= ' '
    b5["text"]= ' '
    b6["text"]= ' '
    b7["text"]= ' '
    b8["text"]= ' '
    b9["text"]= ' '
    
    b1.configure(bg=bg3)
    b2.configure(bg=bg3)
    b3.configure(bg=bg3)
    b4.configure(bg=bg3)
    b5.configure(bg=bg3)
    b6.configure(bg=bg3)
    b7.configure(bg=bg3)
    b8.configure(bg=bg3)
    b9.configure(bg=bg3)

    playerx.set(0)
    playero.set(0)









px = Label(right1,text="Player X: ",pady=pad,padx=2,font=("arial 40 bold"),bg=bg1)
px.grid(row=0,column=0,sticky=W)

ex = Entry(right1, font=('arial 40 bold'), textvariable = playerx, justify = 'left',width=13,state='readonly')
ex.grid(row=0,column=1)



po = Label(right1,text="Player O: ",pady=pad,padx=2,font=("arial 40 bold"),bg=bg1)
po.grid(row=1,column=0,sticky=W)

eo = Entry(right1, font=('arial 40 bold'), textvariable = playero, justify = 'left',width=13,state='readonly')
eo.grid(row=1,column=1)



reset = Button(right2,text='Reset',font=fn,height=2,width=10,bg=bg3,fg='red',command=reset)
reset.grid(row=0,column=0)

new = Button(right2,text='New Game',font=fn,height=2,width=10,bg=bg3,fg='red',command=newgam)
new.grid(row=0,column=1)

ex = Button(right2,text='Exit',font=fn,height=2,width=10,bg=bg3,fg='red',command=frm.destroy)
ex.grid(row=0,column=2)




b1 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b1))
b1.grid(row=0,column=0,sticky=sti)

b2 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b2))
b2.grid(row=0,column=1,sticky=sti)

b3 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b3))
b3.grid(row=0,column=2,sticky=sti)

b4 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b4))
b4.grid(row=1,column=0,sticky=sti)

b5 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b5))
b5.grid(row=1,column=1,sticky=sti)

b6 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b6))
b6.grid(row=1,column=2,sticky=sti)

b7 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b7))
b7.grid(row=2,column=0,sticky=sti)

b8 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b8))
b8.grid(row=2,column=1,sticky=sti)

b9 = Button(left,text=' ',font=fn,height=3,width=8,bg=bg3,command=lambda:checker(b9))
b9.grid(row=2,column=2,sticky=sti)

 
frm.mainloop()
