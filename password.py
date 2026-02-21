#password manager
from tkinter import *
from tkinter import messagebox
from database import *
import mysql.connector
def enter_psswd():   #login
    myfile= open("password.txt","r")
    myfile.seek(0)
    x=myfile.read()
    count=0
    while count<=3:
        count+=1
        psswd=input("\nEnter password:")
        if(x==psswd):
            print("\nCorrect Password ")
            show_main_menu()
            break
        elif count==3:
            print("\n Sorry.. all your turns are over...try again later..")
            break
        else:
            print("\n Incorrect Password ...Please try again")
            
        
    myfile.close()

#enter_psswd()      

def psswd_change():
    import os
    myfile=open("password.txt",'r')
    myfile2=open("password1.txt",'w')
    lower_case=0
    upper_case=0 
    special_char=0 
    digit=0
    print("\n To change the password...Kindly enter your current password")
    n=enter_psswd()
    while True:
        s = input("\nEnter new password:")
        if (len(s) >= 8): 
            for i in  s:
                if (i.islower()):      
                    lower_case+=1
                if (i.isupper()):      
                    upper_case+=1 
                if (i.isdigit()):        
                    digit+=1
                if(i=='@'or i=='$' or i=='_'):      
                    special_char+=1           
        if (lower_case>=1 and upper_case>=1 and special_char>=1 and digit>=1 and lower_case+special_char+upper_case+digit==len(s)): 
            print("\nYour password has been changed succussfully")
            break
        else:
          pass
          print("\nPlease keep a strong password(it should be of 8 characters)... try again")
    myfile2.write(s)
    myfile.close()
    myfile2.close()
    os.remove('password.txt')
    os.rename("password1.txt","password.txt")
