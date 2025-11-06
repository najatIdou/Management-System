from subprocess import call
from tkinter import ttk,Tk
from tkinter import *
from tkinter import messagebox
from tkinter import font
import subprocess
import sys
import mysql.connector
import subprocess
import sys
import pymysql



def get_db_connection():
    return pymysql.connect(
    host='localhost',
    user='root',
    password='IkhanNbabaK25489',
    database='managingsystem'
)




# Functions
def Purchases():
    IDN = txtId.get()
    Password = txtPass.get()

    # Check if any entry field is empty
    if not IDN or not IDN or not Password:
        messagebox.showerror("Error", "All fields are required.")
        return

    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM Person WHERE Id = %s AND Password = %s", (IDN, Password))
        row = cursor.fetchone()
    finally:
        connection.close()

    if row:
        root.destroy()
        subprocess.call([sys.executable, 'Purchases.py'])
    else:
        print('Username or Password is incorrect')
        messagebox.showerror("Error", "Username or Password is incorrect")



# Window
root=Tk()
root.title('MANAGEMENT SYSTEM')
root.geometry('925x500+250+150')
root.resizable(False, False)
root.configure(background='#e1bcb2')

# Frames

leftFrame=Frame(root,bg="#482319",width=460,height=700)
leftFrame.grid(row = 0, column = 0, sticky="w", pady=70)



rightFrame=Frame(root,bg="#e1bcb2",width=460,height=700)
rightFrame.grid(row = 0, column = 0, sticky="w", pady=70,padx=460)

 
 
# Title
lbltitle = Label(root,borderwidth=3
                 ,text='MANAGEMENT SYSTEM', font=('Perpetua',50),background='#ffffff',foreground='#6c3425')
lbltitle.place(x=0,y=0,width=950)


welcome=Label(root,text="WELCOME",bg="#482319",fg="white",font=('Poppins Bold',40))
welcome.place(x=80,y=200)
b=Label(root,text="Hello, this application allows management of the Emsi company",bg="#482319",fg="#A4A4A4",font=('Poppins Bold',8))
b.place(x=70,y=270)


# Image Buttons
btn = PhotoImage(file='LogIn.png')
img=Label(image=btn)



# Load a custom font
custom_font = font.Font(family="Lato", size=12, weight="bold")


welcome=Label(rightFrame,text="Log in required. Please sign in to proceed.",bg="#e1bcb2",fg="#A57150",font=custom_font)
welcome.place(x=80,y=70)

lblId=Label(rightFrame,text="Id",bg='#e1bcb2',font=('sitka small',16))
lblId.place(x=20,y=160,width=150) 
lblPass=Label(rightFrame,text="Password",bg='#e1bcb2',font=('sitka small',16))
lblPass.place(x=20,y=225,width=150) 


txtId=Entry(rightFrame,bd=4,font=('sitka small',15))
txtId.place(x=190,y=155,width=240) 
txtPass=Entry(rightFrame,bd=4,font=('sitka small',15), show="*")
txtPass.place(x=190,y=220,width=240) 


# Buttons

btnsales = Button(rightFrame,image=btn,bg='#e1bcb2',borderwidth=0,highlightthickness=0,activebackground='#e1bcb2',relief='flat',command=Purchases)
btnsales.place(x=135,y=320,width=200)


# Execution
root.mainloop()