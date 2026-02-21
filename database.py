# import the necessary modules
from tkinter import *
from tkinter import messagebox
import mysql.connector

# create a MySQL connection
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="admin",
  database="fine_mgt"
)

# create a Tkinter window
root = Tk()

# create a function to save the fine details to the database
def save_fine(stud_id,Name,Course,fine_type, fine_amount):
            # create a cursor
            mycursor = mydb.cursor()

            # execute the insert statement
            sql = "INSERT INTO fine (stud_id,Name,Course,fine_type, fine_amount) VALUES (%s, %s, %s, %s, %s)"
            val = (stud_id,Name,Course,fine_type, fine_amount)
            mycursor.execute(sql, val)

            # commit the transaction
            mydb.commit()

            # show a message box to confirm that the data is saved
            messagebox.showinfo("Success", "Fine details saved successfully.")

            # print a success message
            print(mycursor.rowcount, "record inserted.")

# create a function to display the form for a specific fine
def show_fine_form(fine_name):
            # create a form to input the fine details
            

            id_ = Label(root, text="Student ID:")
            id_.pack()
            stud_id = Entry(root)
            stud_id.pack()


            Name = Label(root, text="Name:")
            Name.pack()
            name = Entry(root)
            name.pack()

            Course = Label(root, text="Course:")
            Course.pack()
            course = Entry(root)
            course.pack()

            fine_label = Label(root, text=f"{fine_name} Fine")
            fine_label.pack()
            fine_entry = Entry(root)
            fine_entry.pack()

            # create a button to save the fine details
            save_button = Button(root, text="Save", command=lambda: save_fine(stud_id.get(),name.get(),course.get(),fine_name, fine_entry.get()))
            save_button.pack()

# create a function to show the choice window
def show_choice_window():
                # create a window to choose the fine type
                choice_window = Toplevel(root)
                choice_window.title("Choose Fine Type")
                choice_window.geometry("200x200")

                # create a label and buttons for each fine type
                lift_label = Label(choice_window, text="Lift Fine")
                lift_label.pack()
                lift_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Lift"))
                lift_button.pack()

                library_label = Label(choice_window, text="Library Fine")
                library_label.pack()
                library_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Library"))
                library_button.pack()

                attendance_label = Label(choice_window, text="Attendance Fine")
                attendance_label.pack()
                attendance_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Attendance"))
                attendance_button.pack()

                exam_label = Label(choice_window, text="Exam Fine")
                exam_label.pack()
                exam_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Exam"))
                exam_button.pack()

                property_destruction_label = Label(choice_window, text="Property Destruction Fine")
                property_destruction_label.pack()
                property_destruction_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Property Destruction"))
                property_destruction_button.pack()

                misplace_id_label = Label(choice_window, text="Misplace ID Fine")
                misplace_id_label.pack()
                misplace_id_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Misplace ID"))
                misplace_id_button.pack()

                Suspension_label = Label(choice_window, text="Suspension Fine")
                Suspension_label.pack()
                Suspension_button = Button(choice_window, text="Select", command=lambda: show_fine_form("Suspension"))
                Suspension_button.pack()

# create a function to show the main menu
def show_main_menu():
            # create a menu
            menu = Menu(root)
            root.config(menu=menu)

            # create a fines menu
            fines_menu = Menu(menu)
            menu.add_cascade(label="Fines", menu=fines_menu)

            # add an option to show the choice window
            fines_menu.add_command(label="Enter Fine", command=show_choice_window)

# call the show_main_menu function to show the main menu
#password manager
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



