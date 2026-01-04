from cryptography.fernet import Fernet
import sqlite3, hashlib
from tkinter import *
from tkinter import simpledialog

class PasswordManager:
   with sqlite3.connect("passlock_vault.db") as db:
       cursor = db.cursor()
    
   cursor.execute("""
    CREATE TABLE IF NOT EXISTS masterpassword(
    id INTEGER PRIMARY KEY,
    password TEXT NOT NULL);
    """)

   def savePassword(pass1, pass2):
        if(pass1 == pass2):
            hashedPass = pass1
            insertPassword = """INSERT INTO masterpassword(password)
            VALUES(?) """
            PasswordManager.cursor.execute(insertPassword, [(hashedPass)])
            PasswordManager.db.commit()
            GUI.passwordVaultScreen()
        else:
            pass
   
   def getMasterPassword(hashedPass):
       hashedPassCheck = hashedPass
       PasswordManager.cursor.execute("SELECT * FROM masterpassword WHERE id = 1 AND password = ?", [(hashedPassCheck)])
       return PasswordManager.cursor.fetchall()

   def checkPassword(password):
       check = PasswordManager.getMasterPassword(password)
       if check:
           GUI.passwordVaultScreen()
       else:
           GUI.errorMesage()
    
   def addEntry():
       text1 = "Website"
       text2 = "Username"
       text3 = "Password"

       website = GUI.popUp(text1)
       username = GUI.popUp(text2)
       password = GUI.popUp(text3)

       insertFields = """INSERT INTO vault(website,username,password)
       VALUES(?, ?, ?)"""
       PasswordManager.cursor.execute(insertFields, (website, username, password))
       PasswordManager.db.commit
       GUI.passwordVaultScreen()
    
   def removeEntry(input):
       PasswordManager.cursor.execute("DELETE FROM vault WHERE id = ?", (input,))
       PasswordManager.db.commit
       GUI.passwordVaultScreen()

class GUI:
    window = Tk() 
    window.title("PassLock")
    logo = PhotoImage(file= "C:/Users/gavin/OneDrive/Code/Password Manager/Media/spartanlogo.png")
    labels = []
    loginEntry = Entry(window, width= 20, show= "*")


    @staticmethod
    def mainloop():
        GUI.window.iconphoto(False, GUI.logo)
        GUI.window.mainloop()
    
    @staticmethod
    def firstTimeScreen():
        GUI.window.geometry("300x150")
        label = Label(GUI.window, text= "Create Master Password")
        label.config(anchor= CENTER)
        label.pack()

        text = Entry(GUI.window, width= 20)
        text.pack()
        text.focus()

        label1 = Label(GUI.window, text= "Re-enter Password")
        label1.pack()

        text1 = Entry(GUI.window, width= 20)
        text1.pack()

        button = Button(GUI.window, text= "Save", command= lambda : PasswordManager.savePassword(text.get(), text1.get()))
        button.pack(pady= 10)

    def popUp(text):
        answer = simpledialog.askstring("Input", text)
        return answer 

    @staticmethod
    def loginScreen():
        GUI.window.geometry("300x150")
        
        label = Label(GUI.window, text= "Enter Master Password")
        label.config(anchor= CENTER)
        label.pack()
        
        GUI.loginEntry.pack()
        GUI.loginEntry.focus()
        
        label1 = Label(GUI.window)
        label1.pack

        btn = Button(GUI.window, text= "Submit", command= lambda : PasswordManager.checkPassword(GUI.loginEntry.get()))
        btn.pack(pady= 10)
        
    def errorMesage():
        for label in GUI.labels: label.destroy()
        GUI.loginEntry.delete(0, 'end')
        label = Label(GUI.window, text= "Wrong Password. Please try again.")
        label.pack()
        GUI.labels.append(label)

    @staticmethod
    def passwordVaultScreen():
        for widget in GUI.window.winfo_children():
            widget.destroy()
        GUI.window.geometry("700x500")
        
        lbl = Label(GUI.window, text= "PassLock")
        lbl.grid(column= 1)
        btn = Button(GUI.window, text= "+", command= PasswordManager.addEntry)
        btn.grid(column= 1, pady= 10)
        webLabel = Label(GUI.window, text= "Website")
        webLabel.grid(row= 2, column= 0, padx= 80)
        userLabel = Label(GUI.window, text= "Username")
        userLabel.grid(row= 2, column= 1, padx= 80)
        passLabel = Label(GUI.window, text= "Password")
        passLabel.grid(row= 2, column= 2, padx= 80)

gui = GUI()

PasswordManager.cursor.execute("SELECT * FROM masterpassword")
if PasswordManager.cursor.fetchall():
    gui.loginScreen()

else:
    gui.firstTimeScreen()

gui.mainloop()