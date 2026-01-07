from tkinter import *
import sqlite3
import tkinter.messagebox as msg

window = Tk()
window.geometry('900x600')
reg_image = PhotoImage(file = 'medicinebg.png')
bg_label = Label(window,image = reg_image)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
window.title("Medicine Management System")
TopHeadingFrame = Frame(window, width = 700, bd = 1)
TopHeadingFrame.pack(side=TOP)
HeadingLabel = Label(TopHeadingFrame,text='Medicine Management System - Register',font=('Helvetica',24),fg='red',bg='black')
HeadingLabel.grid(row=0,column=0)

MidFrame = Frame(window, width = 600, bd = 1)
MidFrame.pack(side=TOP)


conn = sqlite3.connect('medicine.db')
cursor = conn.cursor()
cursor.execute("""create table if not exist 'userdata'
(Name text, ID int, Username text, Password text, Mobile text, Email text)""")

cursor.execute("""insert into 'userdata'
(Name,ID,Username,Password,Mobile,Email) values(?,?,?,?,?,?)""",
(str(name.get(),str(id.get(),str(username.get(),str(password.get(),str(mobile.get(),str(emailID.get()))
)

conn.commit()
if cursor.rowcount>0:
    msg.showinfo(title:'Confirmation',message:'New user added',icon='info')
else:
    msg.showinfo(title:'Error', Message:'New user not added',icon='warning')



name = StringVar()
name.set('')
NameLabel = Label(MidFrame,text='Name',font=('Helvetica',16),fg='orange',bg='black')
NameLabel.grid(row=1,column=0,padx=10,pady=10)
NameTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=name)
NameTextBox.grid(row=1, column=1, padx=10, pady=10)

id = IntVar()
id.set('')
idLabel = Label(MidFrame,text='ID',font=('Helvetica',16),fg='orange',bg='black')
idLabel.grid(row=2,column=0,padx=10,pady=10)
idTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=id)
idTextBox.grid(row=2, column=1, padx=10, pady=10)

username = StringVar()
username.set('')
usernameLabel = Label(MidFrame,text='User Name',font=('Helvetica',16),fg='orange',bg='black')
usernameLabel.grid(row=3,column=0,padx=10,pady=10)
userTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=username)
userTextBox.grid(row=3, column=1, padx=10, pady=10)

password = StringVar()
password.set('')
passwordLabel = Label(MidFrame,text='Password',font=('Helvetica',16),fg='orange',bg='black')
passwordLabel.grid(row=4,column=0,padx=10,pady=10)
passTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=password)
passTextBox.grid(row=4, column=1, padx=10, pady=10)

mobile = StringVar()
mobile.set('')
mobileLabel = Label(MidFrame,text='Mobile Number',font=('Helvetica',16),fg='orange',bg='black')
mobileLabel.grid(row=5,column=0,padx=10,pady=10)
mobileTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=mobile)
mobileTextBox.grid(row=5, column=1, padx=10, pady=10)

emailID = StringVar()
emailID.set('')
emailIDLabel = Label(MidFrame,text='Email ID',font=('Helvetica',16),fg='orange',bg='black')
emailIDLabel.grid(row=6,column=0,padx=10,pady=10)
emailTextBox = Entry(MidFrame,font=('Helvetica',16),textvariable=emailID)
emailTextBox.grid(row=6, column=1, padx=10, pady=10)

def register():
    pass
def login():
    window.destroy()
    import login

submit_btn = Button(MidFrame,text='SUBMIT',command=register,font=('Helvetica',16),fg='orange',bg='green')
submit_btn.grid(row=7,column=1,padx=10,pady=10)
AlreadyLabel = Label(MidFrame,text='already a User?',font=('Helvetica',16),fg='orange',bg='black')
AlreadyLabel.grid(row=8, column=0, padx=10, pady=10)

login_btn = Button(MidFrame,text='LOGIN',command=login,font=('Helvetica',16),fg='orange',bg='red')
login_btn.grid(row=8,column=1,padx=10,pady=10)

window.mainloop()