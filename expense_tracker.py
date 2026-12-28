import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
    port=int(os.getenv("DB_PORT", "3306"))
)

if connection.is_connected():
    print("Database Connected Successfully")

print()

expenses = []

def show_menu():
    print()
    print('==== Expense Tracker ====')
    print()
    print('1. Add Expense')
    print('2. View Expense')
    print('3. Total Expenses')
    print('4. Exit') 
      
    
def add_expense():
    print()
    amount = float(input('Enter Amount: '))
    category = input('Enter Category: ')
    description = input('Enter Description: ')

    cursor = connection.cursor()

    query = "INSERT INTO expenses (amount, category, description) VALUES (%s, %s, %s)"

    values = (amount, category, description)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    print()
    print('Expense Added Successfully')
    print()    
    
def view_expenses():
    print()
    print('==== All Expenses ====')

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT amount, category, description FROM expenses ORDER BY id")

    records = cursor.fetchall()

    cursor.close()

    if len(records) == 0:
        print()
        print('No expense Currently')

    else:
        expense_counter = 1

        for ex_entries in records:
            print()
            print(f'Expense {expense_counter}')

            for key, value in ex_entries.items():
                if isinstance(value, str):
                    print(f'{key.capitalize()}: {value.capitalize()}')
                else:
                    print(f'{key.capitalize()}: {value}')

            expense_counter += 1
            print()
            print("----------")
            print()   

def total_expenses():
    print()

    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    result = cursor.fetchone()

    cursor.close()

    total = result[0]

    if total is None:
        print('No Expenses Recorded Currently')

    else:
        print('Calculating Total Expenses...')
        print()
        print('-----------------------------')
        print(f'Total Expenses are: {total}')
        print()
    
while True:
    show_menu()
    print()
    choice = input('Enter Your Choice: ')
    
    if  choice == "1":
        add_expense()
    
    elif choice =="2":
        view_expenses()
        
    elif choice == "3":
        total_expenses()
        
    elif choice == "4":
        print()
        print("Exiting Menu..")
        print("Application Closed")
        print()
        break    
  
    else:
        print("Please Enter A Valid Option")    

connection.close()
print("Database Connection Closed Successfully")          
