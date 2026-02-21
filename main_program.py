#main program
from tkinter import *
from tkinter import messagebox
from password import *
from database import *
from show_db import * 
import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="admin",
  database="fine_mgt"
)


print("\n\n\n\n\n WELCOME TO M.E.R.I  FINE MANAGEMENT SYSTEM")
while True:
    print("\n\n1. See previous records.")
    print("2. New entry.")
    print("3. Fine types.")
    print("4. Change password.")
    print("5. Exit.")
    print("\n\n\n")
    ch=int (input("Enter your choice: "))
    
    if(ch==1):        
          show_fine_data()            
    elif(ch==2):
        enter_psswd()
        break
    elif(ch==3):
        show_fine_type()
    elif(ch==4):
        psswd_change()
    elif(ch==5):
        print("\n\nThank you for visiting..")
        break
    else:
        print("Enter the valid choice.")
        
        

          

