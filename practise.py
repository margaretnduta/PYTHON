'''
1. Student Grade Calculator

Use: Input scores, calculate average, determine grade.

Concepts used: If...Else, Functions, User Input, Loops.
'''
def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >=80:
        return  "B"
    elif score >=70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

name= input("Enter the name of the student:  ")
score= float(input("Enter exam score(o-100):  "))
grade= calculate_grade(score)
print(f"{name}'s grade is {grade}")


'''
✅ 2. Simple Budget Tracker

Use: Track income and expenses from the user.

Concepts used: Dictionaries, Lists, String Formatting, Loops.
'''

#start with a dictionary
budget ={
    "income":0,
    "expenses":[]
}

def add_income(amount):
    budget["income"]+=amount

def add_expenses(name,amount):
    budget["expenses"].append({"name":name, "amount":amount})

add_income(20000)
add_expenses("rent",8000)
add_expenses("food",5000)

total_expenses =sum(e["amount"] for e in budget["expenses"])
balance=budget["income"]-total_expenses

print("Total balance: ",balance)




'''✅ 3. To-Do List App (Console-Based)

Use: Add, delete, and list tasks with priorities.

Concepts used: Lists, Functions, Loops, Try...Except.'''


tasks = []

def show_tasks():
    print("\nYour Tasks:")
    for i, task in enumerate(tasks):
        print(f"{i + 1}. {task}")

while True:
    action = input("\nAdd / Show / Quit: ").lower()
    if action == "add":
        task = input("Enter task: ")
        tasks.append(task)
    elif action == "show":
        show_tasks()
    elif action == "quit":
        break



'''
import re
def check_password(password):
    if len(password) < 8:
        return "Too short!"
    if not re.search("[A-Z]", password):
        return "Add uppercase letter!"
    if not re.search("[a-z]", password):
        return "Add lowercase letter!"
    if not re.search("[0-9]", password):
        return "Add number!"
    if not re.search("[@#$%!]", password):
        return "Add special character!"
    return "Strong password!"

print(check_password(input("Enter password: ")))

'''