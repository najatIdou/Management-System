import tkinter
from cProfile import label
from tkinter import ttk, Tk
from tkinter import *
from subprocess import call
from tkinter import messagebox 
import mysql.connector
import subprocess
import sys
import pymysql


# Database and connection Infos
def get_db_connection():
    return pymysql.connect(
    host='localhost',
    user='root',
    password='IkhanNbabaK25489',
    database='managingsystem'
)


# Getting the next Id in a table
def nextId(table):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(f"SELECT MAX(ID) FROM {table}")
    max_id = cursor.fetchone()[0]
    connection.close()
    return max_id + 1 if max_id is not None else 1



# Adding a supplier if does't exist
def addSupplier(supplierName, phoneNumber=""):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT ID FROM Suppliers WHERE FullName = %s", (supplierName,))
    # Fetches the first row from that result.
    row = cursor.fetchone()
    if not row:
        new_id = nextId('Suppliers')
        cursor.execute("INSERT INTO Suppliers (ID, FullName, PhoneNumber) VALUES (%s, %s, %s)", (new_id, supplierName, phoneNumber))
        connection.commit()
        cursor.execute("SELECT ID FROM Suppliers WHERE FullName = %s", (supplierName,))
        row = cursor.fetchone()
    connection.close()
    return row[0]



# Adding a product if does't exist
def addProduct(productName, price=""):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT ID FROM Product WHERE Name = %s", (productName,))
    row = cursor.fetchone()
    if not row:
        new_id = nextId('Product')
        cursor.execute("INSERT INTO Product (ID, Name, Price) VALUES (%s, %s, %s)", (new_id, productName, price))
        connection.commit()
        cursor.execute("SELECT ID FROM Product WHERE Name = %s", (productName,))
        row = cursor.fetchone()
    connection.close()
    return row[0]




# Getting the supplier Id from name
def supplierId(supplierName):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT ID FROM suppliers WHERE FullName = %s", (supplierName,))
    row = cursor.fetchone()
    connection.close()
    return row[0] if row else print('no supplier')



# Getting the product Id from name
def productId(productName):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT ID FROM Product WHERE Name = %s", (productName))
    row = cursor.fetchone()
    connection.close()
    return row[0] if row else print('no product')



# Fetching the data to use in table
def fetchData():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('''
        SELECT Purchases.IDPur, Suppliers.FullName, Suppliers.PhoneNumber, Product.Name, Purchases.FullPrice, Purchases.Quantity
        FROM Purchases
        JOIN Suppliers ON Purchases.IDSupp = Suppliers.ID
        JOIN Product ON Purchases.IDPro = Product.ID
        ORDER BY Purchases.IDPur ASC
    ''')
    rows = cursor.fetchall()
    connection.close()

    for i, row in enumerate(rows):
        # Inserting data into table and styling the table rows
        tag = 'oddrow' if i % 2 == 0 else 'evenrow'
        table.insert('', 'end', values=row, tags=(tag,))





# Functions
def Add():

    # Getting every entry's data
    IDN = txtId.get()
    Name = txtSupp.get()
    Phone = txtPhone.get()
    Product = txtProduct.get()
    Quantity = txtQuantity.get()
    Price = txtPrice.get()

    # Making sure every entry is filled
    if not IDN or not Name or not Product or not Quantity or not Price:
        messagebox.showerror("Error", "All fields are required.")
        return

    # Getting Ids from names
    supplier_id = addSupplier(Name,Phone)
    product_id = addProduct(Product,Price)
 
    # Changing the price to RMB
    FullPrice = float(Price) * float(Quantity)
    FullPriceRMB = f"{FullPrice} RMB"

    # Connection and SQL Query
    connection = get_db_connection()
    cursor = connection.cursor()
    query = "INSERT INTO Purchases (IDPur, IDSupp, IDPro, Quantity, FullPrice) VALUES (%s, %s, %s, %s, %s)"
    values = (IDN, supplier_id, product_id, Quantity, FullPriceRMB)

    # Clear all the entries
    try:
        cursor.execute(query, values)
        connection.commit()
        connection.close()
        # Delete everything from the beginning to the end
        txtId.delete(0, 'end')
        txtSupp.delete(0, 'end')
        txtPhone.delete(0, 'end')
        txtProduct.delete(0, 'end')
        txtQuantity.delete(0, 'end')
        txtPrice.delete(0, 'end')
        table.delete(*table.get_children())
        fetchData()
    except Exception as e:
        messagebox.showerror("Error", f"Error while inserting data: {e}")
        # Useful for undoing changes if an error occurs
        connection.rollback()
        connection.close()




def Modify():

    # Getting every entry's data
    IDN =  txtId.get()
    Name = txtSupp.get()
    Phone = txtPhone.get()
    Product = txtProduct.get()
    Quantity = txtQuantity.get()
    Price = txtPrice.get()

    # Making sure every entry is filled
    if not IDN or not Name or not Phone or not Product or not Quantity or not Price:
        messagebox.showerror("Error", "All fields are required.")
        return

    # Getting Ids from names
    supplier_id = addSupplier(Name,Phone)
    product_id = addProduct(Product,Price)

 
    # Changing the price to RMB
    FullPrice = float(Price) * float(Quantity)
    FullPriceRMB = f"{FullPrice} RMB"

    # Connection and SQL Query
    connection = get_db_connection()
    cursor = connection.cursor()
    query = "UPDATE Purchases SET IDSupp = %s, IDPro = %s, Quantity = %s, FullPrice = %s WHERE IDPur = %s"
    values = (supplier_id, product_id, Quantity, FullPriceRMB, IDN)

    # Clear all the entries
    try:
        cursor.execute(query, values)
        connection.commit()
        connection.close()
        txtId.delete(0, 'end')
        txtSupp.delete(0, 'end')
        txtPhone.delete(0, 'end')
        txtProduct.delete(0, 'end')
        txtQuantity.delete(0, 'end')
        txtPrice.delete(0, 'end')
        table.delete(*table.get_children())
        fetchData()
    except Exception as e:
        messagebox.showerror("Error", f"Error while updating data: {e}")
        connection.rollback()
        connection.close()



def Delete():
    # Getting Id entry's data
    IDN = txtId.get()

    # Check if any entry field is empty
    if not IDN :
        messagebox.showerror("Error", "Id field is required.")
        return

    # Establish a database connection
    connection = get_db_connection()
    cursor = connection.cursor()

    # Prepare the SQL query
    query = """
    DELETE FROM Purchases WHERE IDPur =%s
    """
    values = (IDN)
    # Execute the SQL query
    try:
        cursor.execute(query, values)
        connection.commit()
        connection.close()

                    

        # Clear the entry fields
        txtId.delete(0, 'end')

        # Refresh the table
        table.delete(*table.get_children())
        fetchData()
    except Exception as e:
        print("Error while inserting data: ", e)
        connection.rollback()
        connection.close()

# Logging outs
def Back():
    root.destroy()
    subprocess.call([sys.executable, 'Menu.py'])



# Window
root=Tk()
root.title('MANAGING PURCHASES')
root.state('zoomed')
root.resizable(False, False)
root.configure(background='#e1bcb2')

# Creating exit in menubar
menubar = Menu(root, foreground='black', activebackground='white', activeforeground='black')  
file = Menu(menubar, tearoff=0, foreground='black')

menubar.add_command(label='EXIT',command=quit)

root.config(menu=menubar)



# Title
lbltitle = Label(root,borderwidth=3, relief=SUNKEN
                 ,text='Managing Purchases', font=('Perpetua',40),background='#482319',foreground='white')
lbltitle.place(x=0,y=0,width=1450,height=100)



# Number of purchase
lblNum = Label(root,text='Purchase Number :', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblNum.place(x=10,y=150)
txtId=Entry(root,bd=4,font=('sitka small',15))
txtId.place(x=300,y=155,width=240) 



# Supplier
lblSupp = Label(root,text='Supplier Name :', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblSupp.place(x=10,y=215)
txtSupp=Entry(root,bd=4,font=('sitka small',15))
txtSupp.place(x=300,y=215,width=240) 



# Phone number
lblPhone = Label(root,text='Supplier Phone Number :', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblPhone.place(x=10,y=275)
txtPhone=Entry(root,bd=4,font=('sitka small',15))
txtPhone.place(x=300,y=280,width=240) 



# Product
lblPur = Label(root,text='Product:', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblPur.place(x=10,y=335)
txtProduct=Entry(root,bd=4,font=('sitka small',15))
txtProduct.place(x=300,y=345,width=240)

# Price
lblPrice = Label(root,text='Price:', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblPrice.place(x=10,y=395)
txtPrice=Entry(root,bd=4,font=('sitka small',15))
txtPrice.place(x=300,y=405,width=240) 


# Quantity
lblQuantity = Label(root,text='Quantity:', font=('sitka small',15),bg='#e1bcb2',fg='black')
lblQuantity.place(x=10,y=455)
txtQuantity=Entry(root,bd=4,font=('sitka small',15))
txtQuantity.place(x=300,y=465,width=240)



# Image Buttons
btn = PhotoImage(file='Save.png')
img=Label(image=btn)


btn1 = PhotoImage(file='Modify.png')
img1=Label(image=btn)


btn2 = PhotoImage(file='Delete.png')
img2=Label(image=btn)



# Save Button
btnSave = Button(root,image=btn,bg='#e1bcb2',borderwidth=0,highlightthickness=0,activebackground='#e1bcb2',relief='flat',command=Add)
btnSave.place(x=20,y=600)



# Modify button
btnModify = Button(root,image=btn1,bg='#e1bcb2',borderwidth=0,highlightthickness=0,activebackground='#e1bcb2',relief='flat',command=Modify)
btnModify.place(x=200,y=600)



# Delete button
btnDelete = Button(root,image=btn2,bg='#e1bcb2',borderwidth=0,highlightthickness=0,activebackground='#e1bcb2',relief='flat',command=Delete)
btnDelete.place(x=380,y=600)



# Back button
btnBack = Button(root,text='LOG OUT',font=('Perpetua',18),bg='#6c3425',fg='white',command=Back)
btnBack.place(x=620,y=750,width=150)



# Table
style= ttk.Style()
style.configure('Treeview',rowheight=40)

table = ttk.Treeview(root,columns=(1,2,3,4,5,6),show='headings',style='Treeview')
table.place(x=650,y=150,width=700,height=400)



# Head
table.heading(1,text='Purchase Id')
table.heading(2,text='Supplier Name')
table.heading(3,text='Supplier Phone Number')
table.heading(4,text='Product')
table.heading(5,text='Full Price')
table.heading(6,text='Quantity')


# Determine the column measurements
table.column(1,width=50)
table.column(2,width=100)
table.column(3,width=100)
table.column(4,width=100)
table.column(5,width=40)
table.column(6,width=30)
for column in table["columns"]:
    table.column(column, anchor=CENTER)


# Define tags for row colors
table.tag_configure('oddrow', background='#482319',foreground='white',font=('Miriam',10))
table.tag_configure('evenrow', background='#e1bcb2',foreground='black',font=('Miriam',10))



# Fetch data and displa in the table
fetchData()


# Execution
root.mainloop()

