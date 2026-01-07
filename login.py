from tkinter import *

window = Tk()
window.geometry('900x600')
reg_image = PhotoImage(file = 'medicinebg.png')
bg_label = Label(window,image = reg_image)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
window.title("Medicine Management System")
TopHeadingFrame = Frame(window, width = 700, bd = 1)
TopHeadingFrame.pack(side=TOP)
HeadingLabel = Label(TopHeadingFrame,text='Medicine Management System - Login',font=('Helvetica',24),fg='red',bg='black')
HeadingLabel.grid(row=0,column=0)