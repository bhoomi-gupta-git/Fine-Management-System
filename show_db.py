import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="admin",
  database="fine_mgt"
)
# create a function to show the fine data
def show_fine_data():
    # create a cursor
    mycursor = mydb.cursor()

    # execute the select statement
    mycursor.execute("SELECT * FROM fine")

    
    results = mycursor.fetchall()
    
    for result in results:
        print(result)

#create a function to show fine types and amount     
def show_fine_type():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM fine_type")
    types = mycursor.fetchall()   
    for fine in types:
        print(fine)

